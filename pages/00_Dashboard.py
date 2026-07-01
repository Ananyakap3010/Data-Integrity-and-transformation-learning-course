import streamlit as st
from textwrap import dedent
from components.sidebar import show_sidebar

show_sidebar()

from utils.auth import require_authentication
from utils.session import calculate_level, calculate_rank
from utils.storage import logout_user, save_progress
from utils.theme import load_theme

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Excelra Learning Command Center",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_theme()

# ---------------------------------------------------
# Authentication
# ---------------------------------------------------

require_authentication()

# ---------------------------------------------------
# Session Defaults (unchanged)
# ---------------------------------------------------

if "completed_modules" not in st.session_state:
    st.session_state.completed_modules = []

if "collected_clues" not in st.session_state:
    st.session_state.collected_clues = []

if "badges" not in st.session_state:
    st.session_state.badges = []

if "xp" not in st.session_state:
    st.session_state.xp = 0

if "level" not in st.session_state:
    st.session_state.level = 1

# ---------------------------------------------------
# FIRST-TIME vs RETURNING USER
# ---------------------------------------------------
# `has_visited_dashboard` is expected to be a PERSISTED field (loaded by
# require_authentication()/your login flow from storage, same way
# completed_modules/xp/etc. are restored). If it's not yet in your user
# record, default it to False so a brand-new account sees "Welcome" once,
# then flip it to True and persist it so every later login sees
# "Welcome back". If your storage layer uses a different flag name,
# rename `has_visited_dashboard` below to match it.

if "has_visited_dashboard" not in st.session_state:
    st.session_state.has_visited_dashboard = False

is_first_visit = not st.session_state.has_visited_dashboard

if is_first_visit:
    st.session_state.has_visited_dashboard = True
    if "user_id" in st.session_state:
        save_progress(st.session_state["user_id"])

# ---------------------------------------------------
# Missions (unchanged paths — navigation preserved)
# ---------------------------------------------------

missions = [
    ("🧬 Mission 1 - Case Assignment", "pages/01_Module_Introduction.py"),
    ("🏢 Mission 2 - Pharmaceutical Business", "pages/02_Module_2_Business_Overview.py"),
    ("🔄 Mission 3 - Laboratory Workflow", "pages/03_Module_3_End_to_End_Process.py"),
    ("📖 Mission 4 - Investigation Terminology", "pages/04_Module_4_Key_Terminologies.py"),
    ("👥 Mission 5 - Stakeholders", "pages/05_Module_5_Stakeholders.py"),
    ("🗂️ Mission 6 - Data Landscape", "pages/06_Module_6_Data_Landscape.py"),
    ("📜 Mission 7 - Regulatory Compliance", "pages/07_Module_7_Industry_Standards.py"),
    ("💻 Mission 8 - Technology Ecosystem", "pages/08_Module_8_Technology_Ecosystem.py"),
    ("⚠️ Mission 9 - Current Industry Challenges", "pages/09_Module_9_Current_Challenges.py"),
    ("🤖 Mission 10 - Digital Transformation & AI", "pages/10_Module_10_Data_Engineering_AI.py"),
    ("🕵️ Mission 11 - Investigation Summary", "pages/11_Module_11_Summary.py"),
    ("🏛️ Mission 12 - Final Case Presentation", "pages/12_Module_12_References.py"),
]

# Presentation-only short labels for the roadmap / deliverables — does
# not affect navigation, progress, XP, or badge logic in any way.
STAGE_LABELS = [
    "Business", "Process", "Terminology", "Stakeholders", "Systems",
    "Compliance", "Technology", "Quality", "AI", "Root Cause", "Summary", "Assessment",
]

DELIVERABLE_LABELS = [
    "📋 Client Engagement Brief",
    "🗂 Business Understanding",
    "🔄 Process Map",
    "📖 Data Dictionary",
    "👥 Stakeholder Matrix",
    "🗺 Data Landscape",
    "📋 Compliance Report",
    "⚙ Digital Transformation Assessment",
    "📊 Data Quality Report",
    "🤖 AI Readiness Assessment",
    "🔍 Root Cause Analysis",
    "🏆 Final Assessment",
]

# ---------------------------------------------------
# SINGLE SOURCE OF TRUTH
# ---------------------------------------------------
# Every metric on this page (badges, XP, level, rank, progress bar,
# mission count, final score, certificate eligibility) is derived from
# these two values on every render, so nothing can drift out of sync.
#
#   completed          -> number of missions finished (0-12)
#   assessment_passed  -> whether the 13th stage (Final Assessment) is done
#
# TOTAL_STAGES = 12 missions + 1 Final Assessment = 13

TOTAL_MISSIONS = len(missions)
TOTAL_STAGES = TOTAL_MISSIONS + 1  # + Final Assessment

completed_modules = st.session_state.completed_modules
collected_clues = st.session_state.collected_clues

completed = min(len(completed_modules), TOTAL_MISSIONS)
assessment_passed = st.session_state.get("assessment_passed", False)

stages_completed = completed + (1 if assessment_passed else 0)
overall_percent = round((stages_completed / TOTAL_STAGES) * 100)
mission_progress = stages_completed / TOTAL_STAGES

current_xp = st.session_state.get("xp", 0)
level = calculate_level(current_xp)
st.session_state.level = level
rank = calculate_rank(level)
st.session_state.rank = rank

# --- Dynamic badge roadmap -------------------------------------------------
# Badges are computed fresh every render from `completed` / `assessment_passed`
# rather than read from st.session_state.badges, which is what caused the
# previous badge section to fall out of sync. This list IS the source of
# truth for what's shown; st.session_state.badges is kept in sync below so
# other pages that read it still see the correct values.
# Order below is intentional: 1) Foundation -> 2) Detective -> 3) Specialist
# -> 4) Master Investigator -> 5) Master Investigator Badge (final).

BADGE_ROADMAP = [
    ("🥉", "Foundation Investigator", lambda: completed >= 3),
    ("🥈", "Data Integrity Detective", lambda: completed >= 6),
    ("🥇", "Compliance Specialist", lambda: completed >= 9),
    ("🏆", "Excelra Master Investigator", lambda: completed >= 12),
    ("👑", "Master Investigator Badge", lambda: assessment_passed),
]

earned_badges = [(icon, name) for icon, name, cond in BADGE_ROADMAP if cond()]
earned_badge_names = [name for _, name in earned_badges]

# Keep session state's badge list synced to the computed truth so any other
# page reading st.session_state.badges also sees accurate values.
st.session_state.badges = earned_badge_names
badges = earned_badge_names

next_badge = next((name for _, name, cond in BADGE_ROADMAP if not cond()), None)

if completed < TOTAL_MISSIONS:
    current_name, current_page = missions[completed]
    stage_number = completed + 1
elif not assessment_passed:
    current_name, current_page = ("🏛️ Final Assessment", "pages/13_Final_Assessment.py")
    stage_number = TOTAL_STAGES
else:
    current_name, current_page = ("📜 Certificate", "pages/14_Certificate.py")
    stage_number = TOTAL_STAGES

final_score = st.session_state.get("final_score")
certificate_eligible = (completed == TOTAL_MISSIONS) and assessment_passed

learner = st.session_state.get("learner_name", "Investigator")

# ---------------------------------------------------
# Shared Styles (presentation only)
# ---------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

:root {
    --ec-rose: #E91E63;
    --ec-plum: #7B1FA2;
    --ec-ink: #241429;
    --ec-muted: #7a6b81;
    --ec-green: #16A34A;
    --ec-line: #ECE1EA;
    --ec-surface: #FFFFFF;
}

h1, h2, h3, .xc-display { font-family: 'Space Grotesk', sans-serif; }

/* ---------- Hero ---------- */
.xc-hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #2E1437 0%, #7B1FA2 55%, #C2185B 100%);
    border-radius: 24px;
    padding: 30px 32px;
    margin-bottom: 22px;
    color: white;
    box-shadow: 0 22px 46px -18px rgba(123,31,162,0.45);
}
.xc-hero::after {
    content: "🧬";
    position: absolute;
    font-size: 10rem;
    right: -1.2rem;
    top: -2rem;
    opacity: 0.12;
    transform: rotate(10deg);
}
.xc-pill {
    display: inline-block;
    background: rgba(255,255,255,0.14);
    border: 1px solid rgba(255,255,255,0.28);
    border-radius: 999px;
    padding: 4px 13px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.02em;
    margin-right: 8px;
    position: relative;
}
.xc-hero h1 {
    margin: 14px 0 3px 0;
    font-size: 1.9rem;
    font-weight: 700;
    position: relative;
}
.xc-hero .xc-sub { margin: 0; opacity: 0.85; font-size: 0.92rem; position: relative; }
.xc-hero-stats {
    display: flex; flex-wrap: wrap; gap: 30px;
    margin-top: 20px; position: relative;
}
.xc-hero-stat .k { font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.06em; opacity: 0.75; }
.xc-hero-stat .v { font-size: 1.15rem; font-weight: 700; margin-top: 2px; }

/* ---------- Generic surface card ---------- */
.xc-card {
    background: var(--ec-surface);
    border: 1px solid var(--ec-line);
    border-radius: 18px;
    padding: 20px 22px;
    box-shadow: 0 6px 18px -12px rgba(36,20,41,0.14);
}
.xc-card.accent-plum { border-left: 5px solid var(--ec-plum); }
.xc-card.accent-rose { border-left: 5px solid var(--ec-rose); }
.xc-card.accent-green { border-left: 5px solid var(--ec-green); }

.xc-eyebrow {
    font-size: 11px; font-weight: 800; letter-spacing: 0.07em;
    text-transform: uppercase; color: var(--ec-plum); margin-bottom: 6px;
}

/* ---------- Section label ---------- */
.xc-section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.15rem; font-weight: 700; color: var(--ec-ink);
    margin: 4px 0 2px 0;
}
.xc-section-caption { color: var(--ec-muted); font-size: 0.85rem; margin-bottom: 14px; }

/* ---------- Metric cards ---------- */
.xc-metric {
    background: var(--ec-surface);
    border: 1px solid var(--ec-line);
    border-radius: 16px;
    padding: 16px 10px;
    text-align: center;
    transition: transform 0.18s ease, box-shadow 0.18s ease;
    box-shadow: 0 4px 14px -10px rgba(36,20,41,0.16);
}
.xc-metric:hover { transform: translateY(-3px); box-shadow: 0 10px 22px -12px rgba(123,31,162,0.30); }
.xc-metric .icon { font-size: 1.2rem; }
.xc-metric .val { font-size: 1.3rem; font-weight: 800; color: var(--ec-ink); font-family:'Space Grotesk',sans-serif; }
.xc-metric .lab { font-size: 0.68rem; color: var(--ec-muted); text-transform: uppercase; letter-spacing: 0.05em; margin-top: 2px; }

/* ---------- Roadmap (13 stages) ---------- */
.xc-roadmap {
    display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
    padding: 6px 2px;
}
.xc-node {
    display: flex; align-items: center; gap: 7px;
    border-radius: 12px; padding: 8px 12px;
    font-size: 12px; font-weight: 700;
    border: 1.5px solid var(--ec-line);
    white-space: nowrap;
}
.xc-node .n { font-size: 10px; opacity: 0.6; font-weight: 800; }
.xc-node-done { background: #EAF7EF; border-color: #B7E4C7; color: #0F7A38; }
.xc-node-current { background: linear-gradient(135deg,#FDEAF2,#FBD3E4); border-color: var(--ec-rose); color: #A80050;
    box-shadow: 0 0 0 3px rgba(233,30,99,0.14); }
.xc-node-locked { background: #F5F3F6; border-color: var(--ec-line); color: #B0A5B6; }
.xc-node-final { border-width: 2px; }
.xc-arrow { color: #D8C7DE; font-size: 13px; }

/* ---------- Mission cards ---------- */
.xc-mission {
    border-radius: 16px;
    padding: 15px 16px;
    margin-bottom: 12px;
    border: 1.5px solid var(--ec-line);
    background: var(--ec-surface);
    transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
}
.xc-mission-done { border-color: #B7E4C7; background: #F4FBF6; }
.xc-mission-current { border-color: var(--ec-rose); background: linear-gradient(160deg,#FFF6FA,#FEF0F6);
    box-shadow: 0 10px 24px -16px rgba(233,30,99,0.45); }
.xc-mission-locked { background: #FAFAFA; opacity: 0.72; }
.xc-mission:hover { transform: translateY(-2px); }
.xc-mission-tag {
    display: inline-block; font-size: 10px; font-weight: 800; letter-spacing: 0.05em;
    text-transform: uppercase; padding: 2px 8px; border-radius: 999px; margin-bottom: 6px;
}
.tag-done { background: #DFF5E6; color: #0F7A38; }
.tag-current { background: #FCE0EC; color: #A80050; }
.tag-locked { background: #ECECEC; color: #999; }
.xc-mission-name { font-size: 0.92rem; font-weight: 700; color: var(--ec-ink); }

/* ---------- Badges ---------- */
.xc-badge {
    position: relative;
    border-radius: 18px;
    padding: 18px 10px;
    text-align: center;
    border: 1.5px solid var(--ec-line);
    transition: transform 0.18s ease;
}
.xc-badge:hover { transform: translateY(-3px); }
.xc-badge-earned { background: linear-gradient(160deg,#FFF6FA,#FCE4EF); border-color: #F2B9D3; }
.xc-badge-locked { background: #F7F6F8; filter: grayscale(0.9); opacity: 0.55; }
.xc-badge-icon { font-size: 28px; }
.xc-badge-name { font-size: 11.5px; font-weight: 700; color: var(--ec-ink); margin-top: 6px; line-height: 1.3; }
.xc-badge-final { border-color: #D4AF37 !important; }
.xc-badge-final.xc-badge-earned { background: linear-gradient(160deg,#FFFBEF,#FCEFC7); }
.xc-badge-step {
    position: absolute;
    top: 6px;
    left: 8px;
    font-size: 10px;
    font-weight: 800;
    color: var(--ec-muted);
    background: rgba(255,255,255,0.7);
    border-radius: 999px;
    padding: 1px 6px;
}

/* ---------- Deliverables ---------- */
.xc-deliv {
    border-radius: 14px; padding: 12px 10px; text-align: center;
    font-size: 12px; font-weight: 600; margin-bottom: 10px;
    border: 1.5px solid var(--ec-line);
}
.xc-deliv-on { background: #FFF6FA; color: var(--ec-plum); border-color: #F2CBE0; }
.xc-deliv-off { background: #F5F5F5; color: #ADA5B1; }

/* ---------- Evidence ---------- */
.xc-evidence {
    background: var(--ec-surface);
    border-left: 5px solid var(--ec-rose);
    border: 1px solid var(--ec-line);
    border-left: 5px solid var(--ec-rose);
    padding: 14px 16px;
    border-radius: 14px;
    margin-bottom: 10px;
    box-shadow: 0 4px 14px -10px rgba(36,20,41,0.16);
}
.xc-evidence-scroll {
    max-height: 640px;
    overflow-y: auto;
    padding-right: 6px;
}
.xc-evidence-scroll::-webkit-scrollbar { width: 8px; }
.xc-evidence-scroll::-webkit-scrollbar-track { background: #F5F3F6; border-radius: 8px; }
.xc-evidence-scroll::-webkit-scrollbar-thumb { background: #F2B9D3; border-radius: 8px; }
.xc-evidence-scroll::-webkit-scrollbar-thumb:hover { background: var(--ec-rose); }

/* ---------- Certificate ---------- */
.xc-cert-ready {
    background: linear-gradient(135deg, #EAF7EF, #DFF5E6);
    border: 1.5px solid #B7E4C7;
    border-radius: 20px;
    padding: 26px;
}
.xc-cert-locked {
    background: #FAFAFA;
    border: 1.5px solid var(--ec-line);
    border-radius: 20px;
    padding: 26px;
}
.xc-req-row { display:flex; align-items:center; gap:8px; margin-top:6px; font-size:0.9rem; color: var(--ec-ink); }

.xc-footer { text-align:center; color: var(--ec-muted); font-style: italic; padding: 18px 0 4px 0; font-size: 13.5px; }
</style>
""", unsafe_allow_html=True)


def card(title: str, body: str, accent_class: str = "accent-plum"):
    body_html = "\n".join(line.strip() for line in dedent(body).strip().splitlines())
    st.markdown(
        f'<div class="xc-card {accent_class}">'
        f'<div class="xc-eyebrow">{title}</div>'
        f'<div style="color:var(--ec-ink);line-height:1.6;">{body_html}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------
# Top Bar
# ---------------------------------------------------

header_left, header_right = st.columns([4, 1])

with header_left:
    st.markdown("# 🎓 Excelra Learning Command Center")
    st.caption("Enterprise Data Integrity & AI Readiness Engagement • NC-014")

with header_right:
    st.write("")
    if st.button("🚪 Logout", use_container_width=True):
        logout_user()
        st.switch_page("pages/00_Login.py")

# ---------------------------------------------------
# 1. Hero Section
# ---------------------------------------------------

greeting = f"👋 Welcome, {learner}!" if is_first_visit else f"👋 Welcome back, {learner}!"
subtitle = (
    "Your investigation begins now — Mission 1 is unlocked and ready."
    if is_first_visit
    else "Excelra Data Integrity &amp; Digital Transformation Academy"
)

st.markdown(f"""
<div class="xc-hero">
    <span class="xc-pill">🧑‍💼 Graduate Trainee</span>
    <span class="xc-pill">📁 Enterprise Data Integrity Assessment</span>
    <h1>{greeting}</h1>
    <p class="xc-sub">{subtitle}</p>
    <div class="xc-hero-stats">
        <div class="xc-hero-stat"><div class="k">Current Stage</div><div class="v">{stage_number}/{TOTAL_STAGES} · {current_name}</div></div>
        <div class="xc-hero-stat"><div class="k">XP</div><div class="v">{current_xp}</div></div>
        <div class="xc-hero-stat"><div class="k">Level</div><div class="v">{level} · {rank}</div></div>
        <div class="xc-hero-stat"><div class="k">Progress</div><div class="v">{overall_percent}% complete</div></div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# 2. Continue Learning
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">▶ Continue Learning</div>', unsafe_allow_html=True)

if completed < TOTAL_MISSIONS:
    card(
        "CURRENT MODULE",
        f"""
        <h3 style="margin:0;color:var(--ec-plum);">{current_name}</h3>
        <p style="margin-top:8px;">⏱ Estimated duration: ~15 minutes</p>
        <p style="margin:0;">✅ Completion: {overall_percent}% of the full 13-stage engagement</p>
        """,
        "accent-plum",
    )
    button_label = f"▶ Start Learning — {current_name}" if is_first_visit else f"▶ Resume Learning — {current_name}"
    if st.button(button_label, use_container_width=True, type="primary"):
        st.switch_page(current_page)
elif not assessment_passed:
    card(
        "FINAL STAGE",
        f"""
        <h3 style="margin:0;color:var(--ec-rose);">🏛️ Final Assessment</h3>
        <p style="margin-top:8px;">All 12 missions are complete — the 13th and final stage awaits.</p>
        <p style="margin:0;">A passing score unlocks your certificate and the 👑 Master Investigator Badge.</p>
        """,
        "accent-rose",
    )
    if st.button("⚖ Proceed to Final Assessment", use_container_width=True, type="primary"):
        st.switch_page("pages/13_Final_Assessment.py")
else:
    card(
        "ENGAGEMENT COMPLETE",
        """
        <h3 style="margin:0;color:var(--ec-green);">You've completed every stage.</h3>
        <p style="margin-top:8px;">Your certificate is ready for Case NC-014.</p>
        """,
        "accent-green",
    )
    if st.button("📜 View Certificate", use_container_width=True, type="primary"):
        st.switch_page("pages/14_Certificate.py")

st.divider()

# ---------------------------------------------------
# 3. Learning Progress Metrics
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">📊 Learning Progress</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="xc-section-caption">All figures below are computed live from the same '
    'progress data — no cached or stale values.</div>',
    unsafe_allow_html=True,
)

m1, m2, m3, m4, m5, m6 = st.columns(6)

metric_data = [
    (m1, "📚", "Stages Done", f"{stages_completed}/{TOTAL_STAGES}"),
    (m2, "🏅", "Badges", f"{len(badges)}/5"),
    (m3, "⭐", "XP", current_xp),
    (m4, "📋", "Deliverables", len(collected_clues)),
    (m5, "📈", "Progress", f"{overall_percent}%"),
    (m6, "🎯", "Final Score", final_score if final_score is not None else "—"),
]

for col, icon, label, value in metric_data:
    with col:
        st.markdown(f"""
        <div class="xc-metric">
            <div class="icon">{icon}</div>
            <div class="val">{value}</div>
            <div class="lab">{label}</div>
        </div>
        """, unsafe_allow_html=True)

st.progress(mission_progress)
st.caption(f"Overall engagement progress — {stages_completed} of {TOTAL_STAGES} stages complete (12 missions + Final Assessment).")

st.divider()

# ---------------------------------------------------
# 4. Investigation Roadmap (13 stages)
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">🧭 Investigation Roadmap</div>', unsafe_allow_html=True)
st.markdown('<div class="xc-section-caption">12 missions + the Final Assessment — 13 stages in total.</div>', unsafe_allow_html=True)

roadmap_stage_labels = STAGE_LABELS[:TOTAL_MISSIONS] + ["Final Assessment"]

roadmap_html = '<div class="xc-roadmap">'
for i, label in enumerate(roadmap_stage_labels):
    is_final = (i == TOTAL_STAGES - 1)
    if i < stages_completed:
        css_class = "xc-node-done"
        prefix = "✅"
    elif i == stages_completed:
        css_class = "xc-node-current"
        prefix = "🟢"
    else:
        css_class = "xc-node-locked"
        prefix = "🔒"
    if is_final:
        css_class += " xc-node-final"
        prefix = "👑" if assessment_passed else ("🟢" if i == stages_completed else "🔒")
    roadmap_html += f'<div class="xc-node {css_class}"><span class="n">{i+1:02d}</span>{prefix} {label}</div>'
    if i < len(roadmap_stage_labels) - 1:
        roadmap_html += '<div class="xc-arrow">➜</div>'
roadmap_html += '</div>'

st.markdown(f'<div class="xc-card">{roadmap_html}</div>', unsafe_allow_html=True)

st.divider()

# ---------------------------------------------------
# Mission Grid + Evidence Locker
# ---------------------------------------------------

progress_col, evidence_col = st.columns([1.25, 0.75])

with progress_col:

    st.markdown('<div class="xc-section-title">📈 Mission Cards</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="xc-section-caption">{completed} / {TOTAL_MISSIONS} missions completed</div>', unsafe_allow_html=True)

    mission_cols = st.columns(3)

    for i, (mission_name, page_path) in enumerate(missions):

        with mission_cols[i % 3]:

            if i < completed:
                st.markdown(
                    f'<div class="xc-mission xc-mission-done">'
                    f'<span class="xc-mission-tag tag-done">✅ Completed</span>'
                    f'<div class="xc-mission-name">{mission_name}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                if st.button("📂 Review Mission", key=f"review_{i}", use_container_width=True):
                    st.switch_page(page_path)

            elif i == completed:
                st.markdown(
                    f'<div class="xc-mission xc-mission-current">'
                    f'<span class="xc-mission-tag tag-current">▶ Current</span>'
                    f'<div class="xc-mission-name">{mission_name}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                begin_label = "🚀 Start Mission" if (is_first_visit and i == 0) else "▶ Begin Mission"
                if st.button(begin_label, key=f"start_{i}", use_container_width=True, type="primary"):
                    st.switch_page(page_path)

            else:
                st.markdown(
                    f'<div class="xc-mission xc-mission-locked">'
                    f'<span class="xc-mission-tag tag-locked">🔒 Locked</span>'
                    f'<div class="xc-mission-name">{mission_name}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                st.button("🔒 Locked", disabled=True, key=f"locked_{i}", use_container_width=True)

with evidence_col:

    # -----------------------------------------------
    # Evidence Locker — now a collapsible "folder" that
    # opens on click instead of always rendering full-size.
    # -----------------------------------------------

    # -----------------------------------------------
    # Evidence Locker — collapsible "folder" that opens by
    # default and scrolls internally once it's as tall as the
    # mission grid next to it, instead of growing the page.
    # -----------------------------------------------

    with st.expander(f"📁 Evidence Locker ({len(collected_clues)} items)", expanded=True):
        if not collected_clues:
            st.markdown(
                '<div class="xc-card accent-plum">No evidence has been collected yet. '
                'Complete missions to begin building your investigation board.</div>',
                unsafe_allow_html=True,
            )
        else:
            evidence_html = '<div class="xc-evidence-scroll">'
            for i, clue in enumerate(collected_clues, start=1):
                evidence_html += f"""
<div class="xc-evidence">
<b>📄 Evidence E-{i:03d}</b>
<br><br>
{clue}
<br><br>
<span style="color:var(--ec-green);font-weight:bold;">✅ VERIFIED</span>
</div>
"""
            evidence_html += '</div>'
            st.markdown(evidence_html, unsafe_allow_html=True)

st.divider()

# ---------------------------------------------------
# 5. Investigation Deliverables
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">📋 Investigation Deliverables</div>', unsafe_allow_html=True)
st.markdown('<div class="xc-section-caption">Every deliverable produced during your engagement. Locked items unlock as you progress.</div>', unsafe_allow_html=True)

deliv_cols = st.columns(4)
for i, label in enumerate(DELIVERABLE_LABELS):
    unlocked = i < len(collected_clues)
    css_class = "xc-deliv-on" if unlocked else "xc-deliv-off"
    display_label = label if unlocked else f"🔒 {label.split(' ', 1)[1] if ' ' in label else label}"
    deliv_cols[i % 4].markdown(
        f'<div class="xc-deliv {css_class}">{display_label}</div>',
        unsafe_allow_html=True
    )

st.divider()

# ---------------------------------------------------
# 6. Badges (fully dynamic — computed from completed / assessment_passed)
# Rendered in strict sequence 1 -> 2 -> 3 -> 4 -> 5 (Master), with a
# small step number on each card so the progression order is obvious.
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">🏅 Badges</div>', unsafe_allow_html=True)
st.markdown('<div class="xc-section-caption">Badges unlock automatically, in order, as missions and the Final Assessment are completed.</div>', unsafe_allow_html=True)

badge_cols = st.columns(len(BADGE_ROADMAP))

for step, (col, (icon, name, cond)) in enumerate(zip(badge_cols, BADGE_ROADMAP), start=1):
    earned = cond()
    is_final = (name == "Master Investigator Badge")
    css_class = "xc-badge-earned" if earned else "xc-badge-locked"
    if is_final:
        css_class += " xc-badge-final"
    with col:
        st.markdown(f"""
        <div class="xc-badge {css_class}">
            <span class="xc-badge-step">{step}</span>
            <div class="xc-badge-icon">{icon if earned else "🔒"}</div>
            <div class="xc-badge-name">{name}</div>
        </div>
        """, unsafe_allow_html=True)

if next_badge:
    st.caption(f"🎯 Next up: **{next_badge}** — keep progressing through the roadmap to unlock it.")
else:
    st.caption("🏆 You've earned every badge in the roadmap, including the 👑 Master Investigator Badge. Outstanding work.")

st.divider()

# ---------------------------------------------------
# 7. Excelra Learning Academy
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">🎓 Excelra Learning Academy</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="xc-card accent-plum">
    <b style="color:var(--ec-plum);">Current Course</b><br>
    ✅ Data Integrity &amp; Digital Transformation
    <br><br>
    <b style="color:var(--ec-plum);">Upcoming Learning Paths</b><br>
    <span class="xc-pill" style="color:var(--ec-plum);background:#FBEFF6;border-color:#F2CBE0;">🧬 Drug Discovery</span>
    <span class="xc-pill" style="color:var(--ec-plum);background:#FBEFF6;border-color:#F2CBE0;">💊 Drug Development Lifecycle</span>
    <span class="xc-pill" style="color:var(--ec-plum);background:#FBEFF6;border-color:#F2CBE0;">🧪 Clinical Trials</span>
    <span class="xc-pill" style="color:var(--ec-plum);background:#FBEFF6;border-color:#F2CBE0;">📊 Clinical Data Management</span>
    <span class="xc-pill" style="color:var(--ec-plum);background:#FBEFF6;border-color:#F2CBE0;">🛡 Pharmacovigilance</span>
    <span class="xc-pill" style="color:var(--ec-plum);background:#FBEFF6;border-color:#F2CBE0;">🏥 Healthcare Data Standards</span>
</div>
""", unsafe_allow_html=True)

# FIX: this now actually navigates to the Academy page instead of just
# showing a toast.
if st.button("🚀 Explore Academy", use_container_width=True):
    st.switch_page("pages/other_courses.py")

st.divider()

# ---------------------------------------------------
# 8. Maya's Recommendations
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">👩‍🔬 Maya\'s Recommendations</div>', unsafe_allow_html=True)

if completed < TOTAL_MISSIONS:
    if completed < 8:
        recommendation = (
            f"Complete **{missions[completed][0]}** to keep building the evidence board — "
            f"you're {completed}/{TOTAL_MISSIONS} missions in ({stages_completed}/{TOTAL_STAGES} stages overall)."
        )
    elif completed < 9:
        recommendation = "Complete Module 9 to unlock the **🥇 Compliance Specialist** badge."
    elif completed < 12:
        remaining = TOTAL_MISSIONS - completed
        recommendation = f"You're only **{remaining} mission{'s' if remaining != 1 else ''}** away from the Final Assessment."
    else:
        recommendation = "Review Compliance and AI Readiness before taking the Final Assessment — your last stage."
    st.info(f"💡 {recommendation}")
elif not assessment_passed:
    st.info("💡 Every mission is complete — review your weakest topics, then take the Final "
            "Assessment when you're ready. You only get one official attempt.")
else:
    st.success("💡 You've completed the full 13-stage engagement and earned your certification. "
               "Consider exploring the next Excelra Learning Academy path.")

st.divider()

# ---------------------------------------------------
# 9. Certificate Section
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">📜 Certificate</div>', unsafe_allow_html=True)

if certificate_eligible:
    st.markdown(f"""
    <div class="xc-cert-ready">
        <div class="xc-eyebrow" style="color:var(--ec-green);">CERTIFICATE READY</div>
        <h3 style="margin:6px 0 4px 0;color:var(--ec-green);">🎉 Congratulations, {learner}!</h3>
        <p style="margin:0;color:var(--ec-ink);">All {TOTAL_STAGES} stages are complete and the Final Assessment has been passed.</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("📜 View Certificate", use_container_width=True, key="cert_bottom", type="primary"):
        st.switch_page("pages/14_Certificate.py")
else:
    req_mission_icon = "✅" if completed == TOTAL_MISSIONS else "⬜"
    req_assessment_icon = "✅" if assessment_passed else "⬜"
    st.markdown(f"""
    <div class="xc-cert-locked">
        <div class="xc-eyebrow" style="color:var(--ec-muted);">CERTIFICATE LOCKED</div>
        <h3 style="margin:6px 0 10px 0;color:var(--ec-ink);">🔒 Requirements</h3>
        <div class="xc-req-row">{req_mission_icon} Complete all {TOTAL_MISSIONS} missions ({completed}/{TOTAL_MISSIONS} done)</div>
        <div class="xc-req-row">{req_assessment_icon} Pass the Final Assessment (65% minimum)</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------------------------------------------------
# Message from Maya (status narrative — unchanged logic)
# ---------------------------------------------------

st.markdown('<div class="xc-section-title">👩‍🔬 Message from Maya</div>', unsafe_allow_html=True)

if completed < TOTAL_MISSIONS:
    st.info(f"""
Excellent work, Investigator.

You've successfully completed **{completed} of {TOTAL_MISSIONS} investigation missions** ({stages_completed}/{TOTAL_STAGES} stages overall).

Every document you've reviewed and every clue you've collected has helped narrow the investigation.

Keep gathering evidence.

Remember...

**The strongest investigations are built on facts, not assumptions.**
""")
elif not assessment_passed:
    st.success("""
Outstanding work.

Every investigation mission has now been completed.

The evidence has been collected. The timeline has been reconstructed.

The official closure of **Case NC-014** now depends on you — one stage remains.
""")
else:
    st.success("""
Congratulations, Investigator.

You successfully completed the Excelra Learning Portal.

Case NC-014 has been officially closed.

Thank you for helping build a trusted, AI-ready data ecosystem.

We look forward to seeing you on your next learning path.
""")

# ---------------------------------------------------
# 10. Footer
# ---------------------------------------------------

st.markdown("""
<div class="xc-footer">
"Every trusted AI solution begins with trusted data. Continue building your expertise with Excelra."
</div>
""", unsafe_allow_html=True)

st.caption("""
🎓 Excelra Learning Command Center

Data Integrity &amp; Digital Transformation Academy

© Excelra
""")