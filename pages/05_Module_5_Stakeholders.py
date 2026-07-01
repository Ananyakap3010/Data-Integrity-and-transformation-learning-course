import streamlit as st
from utils.auth import require_authentication
from utils.storage import save_progress
from utils.theme import load_theme
from components.sidebar import show_sidebar

show_sidebar()
# ---------------------------------------------------
# Authentication
# ---------------------------------------------------

require_authentication()

st.set_page_config(
    page_title="Module 5 – Stakeholders & Roles",
    page_icon="🧬",
    layout="wide"
)

load_theme()

# ---------------------------------------------------
# Session Defaults (unchanged)
# ---------------------------------------------------

if "completed_modules" not in st.session_state:
    st.session_state.completed_modules = []

if "collected_clues" not in st.session_state:
    st.session_state.collected_clues = []

if "xp" not in st.session_state:
    st.session_state.xp = 0

if "level" not in st.session_state:
    st.session_state.level = 1

if "badges" not in st.session_state:
    st.session_state.badges = []

# ---------------------------------------------------
# Per-question attempt state — initialised once only
# ---------------------------------------------------

for _q in ["m5_q1", "m5_q2"]:
    if f"{_q}_attempts" not in st.session_state:
        st.session_state[f"{_q}_attempts"] = 0
    if f"{_q}_correct" not in st.session_state:
        st.session_state[f"{_q}_correct"] = False
    if f"{_q}_reveal" not in st.session_state:
        st.session_state[f"{_q}_reveal"] = False

# ---------------------------------------------------
# Completion guard — evaluated ONCE at top
# XP is NEVER awarded anywhere else in this file
# ---------------------------------------------------

already_completed = 5 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl5-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl5-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl5-status{ color:green; font-weight:bold; }
.exl5-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl5-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl5-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl5-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl5-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl5-profile{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:18px;
    padding:18px;
    margin-bottom:14px;
}
.exl5-profile .exl5-role{
    color:#b0005b;
    font-weight:700;
    font-size:1.0rem;
    margin-bottom:6px;
}
.exl5-profile .exl5-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl5-profile p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl5-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:16px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.8deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl5-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl5-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl5-ev-badge{
    display:inline-block;
    background:#e8639f;
    color:#fff;
    font-size:0.75rem;
    font-weight:700;
    padding:3px 10px;
    border-radius:999px;
    margin-bottom:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Hero
# ---------------------------------------------------

st.markdown("""
<div class="exl5-hero">
<h2>👥 Mission 5: Understanding the People Behind the Data</h2>
<span class="exl5-status">● Engagement Active — Stakeholder Discovery</span>
<hr>
<p style="color:#5a1336;">
The data journey is mapped. Now Excelra identifies the people responsible for creating,
reviewing, approving, transforming, and consuming that data — because Data Integrity is
never owned by one person.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(5 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
✅ Engagement Kickoff Complete

✅ Business Understanding Complete

✅ Process Discovery Complete

✅ Terminology Foundation Complete

🟢 Stakeholder Discovery In Progress

⬜ Enterprise Data Landscape Mapped

⬜ Compliance Assessment

⬜ Digital Transformation & Technology Assessment

⬜ Current Challenges

⬜ Data Engineering & AI

⬜ Summary

⬜ Recommendations
"""
st.code(timeline)

# ---------------------------------------------------
# Maya Briefing
# ---------------------------------------------------

col_a, col_b = st.columns([1, 2])

with col_a:
    st.markdown("""
    <div class="exl5-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl5-glass">
    We've understood the client's business and mapped the data journey. Now we need to
    identify the people responsible for creating, reviewing, approving, transforming,
    and using that data.
    <br><br>
    Data Integrity is not owned by one team. It is a shared responsibility — and when
    something goes wrong, understanding who was responsible at each step is exactly
    what lets us trace the issue without making assumptions.
    <br><br>
    Today's mission: understand every stakeholder's role before we continue the investigation.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Client Scenario
# ---------------------------------------------------

st.subheader("🗒️ Client Scenario")

st.markdown("""
<div class="exl5-glass">
<b style="color:#b0005b;">What happens when one stakeholder skips their responsibility?</b>
<p style="font-size:0.88rem;color:#5a1336;margin-top:8px;">
A Data Engineer updates a dataset in the integration pipeline without logging the change.
Quality Assurance reviews the output but has no way to verify what changed or why.
Regulatory Affairs approves based on QA's sign-off.
The Analytics team consumes the data and the AI model produces different results from
last week — but no one can trace why, because the change was never documented.
<br><br>
Every stakeholder completed their task. But one skipped the documentation step and the
entire chain lost its integrity. This is exactly the situation Excelra is investigating.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Stakeholder Collaboration Flow
# ---------------------------------------------------

st.markdown("#### 🔄 How Data Ownership Changes Across the Lifecycle")

st.markdown("""
<div class="exl5-flow">
    <div class="exl5-flow-step">Research Scientist</div>
    <div class="exl5-flow-arrow">➜</div>
    <div class="exl5-flow-step">Data Engineer</div>
    <div class="exl5-flow-arrow">➜</div>
    <div class="exl5-flow-step">Data Analyst / Bioinformatician</div>
    <div class="exl5-flow-arrow">➜</div>
    <div class="exl5-flow-step">Quality Assurance</div>
    <div class="exl5-flow-arrow">➜</div>
    <div class="exl5-flow-step">Regulatory Affairs</div>
    <div class="exl5-flow-arrow">➜</div>
    <div class="exl5-flow-step">Business / Analytics Users</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("👥", "Identify Roles", "Know who creates, transforms, reviews, and approves client data."),
    ("🔗", "Understand Ownership", "See how data ownership shifts across the lifecycle."),
    ("⚠️", "Spot Risk", "Recognize how a missed responsibility causes downstream impact."),
    ("🤝", "See Collaboration", "Understand why Data Integrity requires every team."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl5-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Pharma_Data_Integrity mod 5.mp4")

# ---------------------------------------------------
# Stakeholder Profile Cards
# ---------------------------------------------------

st.subheader("👥 Stakeholder Profiles")


def profile_card(icon, role, responsibilities, systems, data_owned, why_matters, risk):
    resp_html = "".join(f"<p>• {r}</p>" for r in responsibilities)
    sys_html = "".join(f"<p>• {s}</p>" for s in systems)
    with st.expander(f"{icon}  {role}"):
        st.markdown(f"""
        <div class="exl5-profile" style="margin-bottom:0;">
            <div class="exl5-label">Responsibilities</div>
            {resp_html}
            <div class="exl5-label">Systems They Interact With</div>
            {sys_html}
            <div class="exl5-label">Data They Own</div>
            <p>{data_owned}</p>
            <div class="exl5-label">Why Their Role Matters</div>
            <p>{why_matters}</p>
            <div class="exl5-label">Risk If This Role Fails</div>
            <p>{risk}</p>
        </div>
        """, unsafe_allow_html=True)


profile_card(
    "🔬", "Research Scientist",
    ["Design and conduct experiments", "Generate primary scientific data",
     "Interpret results and document findings", "Identify data anomalies immediately"],
    ["Electronic Lab Notebooks (ELN)", "LIMS", "Chemical databases"],
    "Raw experimental data — the source of everything downstream.",
    "The Research Scientist creates the original record. If this record is incomplete or inaccurate, every downstream process builds on a flawed foundation.",
    "Inaccurate source data propagates silently through integration, AI training, and analytics, producing results no one can trust.",
)

profile_card(
    "⚙️", "Data Engineer",
    ["Build and maintain data pipelines", "Integrate data from multiple systems",
     "Transform and standardize data formats", "Log all changes with metadata"],
    ["ETL tools", "Data warehouses", "Cloud platforms", "Data pipeline orchestrators"],
    "Transformed, integrated datasets ready for analysis.",
    "Data Engineers control how raw data moves and changes. Every transformation must be logged so Data Lineage remains intact.",
    "An undocumented transformation is invisible to every downstream reviewer — discrepancies appear at the analytics layer with no traceable cause.",
)

profile_card(
    "📊", "Data Analyst",
    ["Analyse integrated datasets", "Produce reports and visualizations",
     "Identify data quality issues", "Support research and business decisions"],
    ["BI tools", "Statistical packages", "Analytics platforms"],
    "Analysis outputs and reports consumed by research leadership.",
    "Data Analysts surface insights from data — but they can only produce reliable findings if the data they receive has been through proper validation.",
    "Incorrect or incomplete data passed to an analyst becomes an incorrect business decision — often without any visible warning.",
)

profile_card(
    "🧬", "Bioinformatician",
    ["Process and interpret biological datasets", "Run computational analyses",
     "Manage large-scale genomic or molecular data", "Validate bioinformatics pipelines"],
    ["Bioinformatics platforms", "Sequence databases", "HPC clusters"],
    "Biological analysis outputs feeding into drug discovery and clinical research.",
    "Bioinformaticians sit at the intersection of science and data engineering — pipeline errors here can silently alter scientific conclusions.",
    "A mis-configured pipeline parameter can shift every downstream result without producing an obvious error message.",
)

profile_card(
    "🔒", "Quality Assurance (QA)",
    ["Review datasets and processes for compliance", "Conduct Data Integrity assessments",
     "Ensure regulatory standards are met", "Approve data for downstream use"],
    ["Document management systems", "Audit trail viewers", "Regulatory databases"],
    "Formal approval records and compliance assessments.",
    "QA is the last structured checkpoint before data is used for regulatory decisions. Their approval signals that records are trustworthy.",
    "If QA approves data without adequate review, non-compliant or incorrect records enter regulatory submissions.",
)

profile_card(
    "📋", "Regulatory Affairs",
    ["Prepare and submit regulatory dossiers", "Ensure data meets submission standards",
     "Liaise with regulatory agencies", "Verify data traceability for submissions"],
    ["Regulatory submission systems", "Document repositories", "Dossier management tools"],
    "Regulatory submission packages and supporting evidence.",
    "Regulatory Affairs is accountable to external agencies. Submission data must be fully traceable, accurate, and complete.",
    "A traceability gap found by a regulator can delay approvals, trigger inspections, or result in product recalls.",
)

profile_card(
    "📁", "Project Manager",
    ["Coordinate activities across teams", "Manage timelines and deliverables",
     "Escalate risks and blockers", "Ensure governance processes are followed"],
    ["Project management platforms", "Communication tools", "Status dashboards"],
    "Project plans, risk logs, and governance records.",
    "Project Managers ensure that Data Integrity activities are resourced, prioritized, and completed on schedule across every team.",
    "A skipped governance step or missed deadline can delay a module, create a compliance gap, or expose the client to unnecessary risk.",
)

profile_card(
    "💻", "IT / System Administrator",
    ["Maintain and validate systems", "Manage access controls and user accounts",
     "Ensure audit trail functionality", "Support system security and backups"],
    ["Enterprise systems", "Access management tools", "Infrastructure platforms"],
    "System availability, access logs, and configuration records.",
    "IT ensures that the systems holding all other stakeholders' data remain secure, validated, and correctly configured.",
    "An unvalidated system or incorrect access control can compromise the integrity of every record stored within it.",
)

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl5-notebook">📌 Who owns this dataset at each stage?</div>
<div class="exl5-notebook">📌 Who validates it — and what do they check?</div>
<div class="exl5-notebook">📌 Who approves it before downstream use?</div>
<div class="exl5-notebook">📌 Who consumes it — and what decisions does it inform?</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Excelra's Assessment Perspective
# ---------------------------------------------------

st.subheader("🔗 Stakeholder Value Chain")

st.markdown("""
| Stage | Responsible Stakeholder |
|---|---|
| Data Creation | Research Scientist |
| Data Processing | Data Engineer |
| Data Analysis | Data Analyst / Bioinformatician |
| Data Validation | Data Engineer + QA |
| Quality Review | Quality Assurance |
| Compliance | Regulatory Affairs |
| Analytics & Decisions | Analytics Users + Leadership |
""")

st.success("""
👩‍💼 **Maya:** Each stakeholder holds a specific responsibility. When one is missed or
undocumented, the downstream impact is invisible to every subsequent reviewer — exactly
the pattern observed in this client's AI inconsistency issue.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module5_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module5_show_completion", False):

    st.balloons()

    st.success("🎉 Stakeholder Map Verified!")

    st.markdown("""
    <div class="exl5-deliverable">
        <span class="exl5-ev-badge">📂 EVIDENCE ID: E-005</span>
        <h4>👥 Stakeholder Responsibility Matrix</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        You have successfully identified every key stakeholder involved in the client's
        Data Integrity lifecycle and documented their responsibilities, ownership, and
        interactions across the enterprise data ecosystem.
        <br><br>
        <b>Key Finding:</b><br>
        Each stakeholder holds a specific responsibility. When one is missed or undocumented,
        the downstream impact is invisible to every subsequent reviewer — exactly the pattern
        observed in this client's AI inconsistency issue.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 5 Completed

📂 Evidence Added: Stakeholder Responsibility Matrix

Investigation Progress: 5 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Investigate the types of data generated across the lifecycle and how evidence is created, recorded, and preserved.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 6", use_container_width=True, type="primary"):
            st.session_state.module5_show_completion = False
            st.switch_page("pages/06_Module_6_Data_Landscape.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module5_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module5_show_completion = False
            st.rerun()

    st.stop()

# ---------------------------------------------------
# 🔐 EVIDENCE VERIFICATION
# 2 questions — 2-attempt hint → reveal.
# XP is ONLY awarded inside the unlock button block below,
# and only when already_completed is False.
# ---------------------------------------------------

st.subheader("🔐 Evidence Verification")

st.caption(
    "👩‍💼 Maya: Before I add the Stakeholder Matrix to your case file, apply what you've learned."
)

questions = [
    {
        "key": "m5_q1",
        "prompt": "1️⃣ A Data Engineer transforms a dataset but doesn't log the change. "
                  "Which principle of Data Integrity has most clearly been violated?",
        "options": [
            "Model Explainability",
            "Traceability — the change cannot be followed or verified downstream",
            "Bioactivity measurement",
            "Feature Engineering",
        ],
        "answer": "Traceability — the change cannot be followed or verified downstream",
        "hint": "Think about which principle lets investigators follow every change a record goes through.",
        "explanation": "Traceability requires that every transformation is logged so it can be followed end-to-end. An undocumented change breaks this chain for every reviewer that follows.",
        "why_it_matters": "This is the exact gap Excelra identified in the client's pipeline — a silent transformation that no downstream stakeholder could see or verify.",
    },
    {
        "key": "m5_q2",
        "prompt": "2️⃣ Quality Assurance approves a dataset without fully reviewing it. "
                  "Which stakeholder is most immediately affected next?",
        "options": [
            "The Research Scientist who generated the original data",
            "The IT System Administrator",
            "Regulatory Affairs, who will rely on QA's approval for a submission",
            "The Project Manager's timeline",
        ],
        "answer": "Regulatory Affairs, who will rely on QA's approval for a submission",
        "hint": "Look at the Stakeholder Value Chain — who comes directly after Quality Assurance?",
        "explanation": "Regulatory Affairs trusts QA's sign-off as confirmation that the data meets compliance standards. An incomplete QA review silently passes a risk directly into the regulatory submission.",
        "why_it_matters": "Regulators hold Regulatory Affairs accountable for what's submitted — not QA. A traceability gap found during inspection can delay the entire programme.",
    },
]

for q in questions:
    ak = f"{q['key']}_attempts"
    ck = f"{q['key']}_correct"
    rk = f"{q['key']}_reveal"

    st.markdown(f"**{q['prompt']}**")

    choice = st.radio(
        "Select one:",
        q["options"],
        index=None,
        key=f"{q['key']}_choice",
        label_visibility="collapsed",
        disabled=st.session_state[ck],
    )

    btn_label = "Check Answer" if st.session_state[ak] == 0 else "Check Answer (Final Attempt)"

    if not st.session_state[ck]:
        if st.button(btn_label, key=f"{q['key']}_submit"):
            if choice is None:
                st.warning("⚠️ Please select an answer first.")
            else:
                st.session_state[ak] += 1
                if choice == q["answer"]:
                    st.session_state[ck] = True
                elif st.session_state[ak] >= 2:
                    st.session_state[rk] = True

    if st.session_state[ck]:
        st.success("✅ Correct")
    elif st.session_state.get(rk):
        st.error("❌ Not quite — here's the answer:")
        st.info(f"""
**Correct answer:** {q['answer']}

**Why:** {q['explanation']}

**Why it matters on this engagement:** {q['why_it_matters']}
""")
    elif st.session_state[ak] == 1:
        st.warning(f"💡 Hint: {q['hint']}")

    st.markdown("---")

all_resolved = all(
    st.session_state.get(f"{q['key']}_correct") or st.session_state.get(f"{q['key']}_reveal")
    for q in questions
)

# ---------------------------------------------------
# Unlock button — only shown when not already completed.
# st.session_state.xp += 25 lives ONLY here.
# Pressing the button multiple times before rerun is safe because
# rerun() is called immediately after the state update.
# ---------------------------------------------------

if all_resolved and not already_completed:
    if st.button("🔓 Unlock Stakeholder Responsibility Matrix", use_container_width=True):

        st.toast("📂 Stakeholder Responsibility Matrix added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(5)
        st.session_state.current_module = 6
        st.session_state.xp += 25

        if "Stakeholder Responsibility Matrix" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Stakeholder Responsibility Matrix")

        save_progress(st.session_state["user_id"])

        st.session_state.module5_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 6", use_container_width=True, type="primary"):
            st.switch_page("pages/06_Module_6_Data_Landscape.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")