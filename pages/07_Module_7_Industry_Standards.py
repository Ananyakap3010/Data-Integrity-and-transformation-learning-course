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
    page_title="Module 7 – Industry Standards",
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

for _q in ["m7_q1", "m7_q2"]:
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

already_completed = 7 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl7-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl7-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl7-status{ color:green; font-weight:bold; }
.exl7-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl7-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl7-standard-card{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:18px;
    margin-bottom:0;
}
.exl7-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl7-standard-card p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl7-alcoa-chip{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:12px;
    padding:10px 14px;
    font-weight:700;
    color:#b0005b;
    font-size:0.82rem;
    text-align:center;
}
.exl7-risk{
    background:linear-gradient(135deg,#fff5f9,#fff);
    border-left:4px solid #e8639f;
    border-radius:10px;
    padding:12px 16px;
    margin-bottom:10px;
    font-size:0.87rem;
    color:#5a1336;
}
.exl7-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.5deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl7-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl7-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl7-ev-badge{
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
<div class="exl7-hero">
<h2>🧬 Mission 7: Examine Industry Standards</h2>
<span class="exl7-status">● Investigation Active — Compliance Review</span>
<hr>
<p style="color:#5a1336;">
The Laboratory Data Inventory confirmed that the same sample exists across multiple records.
Inspector Morgan must now determine whether those records comply with pharmaceutical regulations
and Data Integrity requirements. Understanding industry standards is essential before evaluating
whether the documented discrepancy represents a compliance issue.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(7 / 12)

st.subheader("🕒 Investigation Timeline")
timeline = """
✅ Case Assigned

✅ Investigation Briefing Complete

✅ Pharmaceutical Workflow Reviewed

✅ Investigation Terminology Learned

✅ Stakeholder Analysis Complete

✅ Data Landscape Reviewed

🟢 Industry Standards Investigation In Progress

⬜ Technology Ecosystem

⬜ Root Cause
"""
st.code(timeline)

# ---------------------------------------------------
# Data Integrity Journey
# ---------------------------------------------------

st.subheader("🧬 Data Integrity Journey")

cols = st.columns(8)

stages = [
    "Business\nOverview",
    "Laboratory\nAnalyst",
    "Reviewer",
    "Quality\nControl",
    "Quality\nAssurance",
    "Lab\nManager",
    "IT &\nSystems",
    "Regulatory\nAuthorities"
]

for i, stage in enumerate(stages):
    if i == 6:
        cols[i].success(stage)
    else:
        cols[i].info(stage)

# ---------------------------------------------------
# Maya Briefing
# ---------------------------------------------------

col_a, col_b = st.columns([1, 2])

with col_a:
    st.markdown("""
    <div class="exl7-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍🔬</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Chief Data Integrity Officer<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl7-glass">
    Excellent work, Investigator. We've identified where laboratory evidence is stored.
    <br><br>
    Now Inspector Morgan needs to determine whether those records comply with the regulations
    that govern pharmaceutical operations. Industry standards define how laboratory data must be
    created, maintained, reviewed, and protected throughout its lifecycle.
    <br><br>
    Today's mission explores the regulatory framework that helps investigators evaluate whether
    proper Data Integrity practices were followed.
    <br><br>
    <b>Trustworthy records are not created by chance — they are maintained through standardized
    procedures and regulatory compliance.</b>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🏛️", "Know the Regulators", "Identify the major pharmaceutical regulatory authorities."),
    ("📋", "GMP, ALCOA+, Part 11", "Explain the purpose of GMP, ALCOA+, and 21 CFR Part 11."),
    ("🛡️", "Trustworthy Records", "Understand how regulations support trustworthy laboratory records."),
    ("🔍", "Why It Matters", "Recognize why compliance is essential during Data Integrity investigations."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl7-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

st.caption("Understanding industry standards helps investigators determine whether laboratory records "
           "were created, maintained, and reviewed according to accepted regulatory expectations.")

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Investigation Briefing")
st.video("assets/videos/The_Gold_Standard 7.mp4")

st.caption("""
👩‍🔬 **Maya's Briefing** — Inspector Morgan has identified where the laboratory data exists. The next
step is determining whether those records comply with pharmaceutical regulations. This briefing covers
how global standards such as GMP, ALCOA+, and 21 CFR Part 11 ensure laboratory records remain accurate,
traceable, complete, and inspection-ready.
""")

# ---------------------------------------------------
# Regulatory Authorities (dropdowns)
# ---------------------------------------------------

st.subheader("🏛️ Regulatory Authorities in Scope")


def standard_card(icon, name, body):
    with st.expander(f"{icon}  {name}"):
        st.markdown(f'<div class="exl7-standard-card" style="margin-bottom:0;"><p>{body}</p></div>',
                    unsafe_allow_html=True)


standard_card(
    "🇺🇸", "FDA — U.S. Food and Drug Administration",
    "The FDA regulates pharmaceutical products marketed in the United States. The agency inspects "
    "manufacturing facilities and reviews documentation to ensure compliance with Data Integrity "
    "requirements."
)

standard_card(
    "🇪🇺", "EMA — European Medicines Agency",
    "The EMA coordinates scientific evaluation and monitoring of medicines across the European "
    "Union. It promotes high standards of quality, safety, and efficacy."
)

standard_card(
    "🌍", "WHO — World Health Organization",
    "WHO publishes internationally recognized Good Manufacturing Practices and Data Integrity "
    "guidance used by many countries."
)

standard_card(
    "🇮🇳", "CDSCO — Central Drugs Standard Control Organization",
    "India's national regulatory authority responsible for approval, inspection, and regulation of "
    "pharmaceuticals."
)

# ---------------------------------------------------
# Core Standards (dropdowns)
# ---------------------------------------------------

st.subheader("📖 Core Standards")

with st.expander("🏭  Good Manufacturing Practices (GMP)"):
    st.markdown("""
    <div class="exl7-standard-card" style="margin-bottom:0;">
    <div class="exl7-label">Purpose</div>
    <p>GMP ensures products are consistently produced and controlled according to quality standards.</p>
    <div class="exl7-label">Covers</div>
    <p>Documentation, Equipment, Personnel, Facilities, and Quality Systems.</p>
    </div>
    """, unsafe_allow_html=True)

with st.expander("💻  21 CFR Part 11"):
    st.markdown("""
    <div class="exl7-standard-card" style="margin-bottom:0;">
    <div class="exl7-label">Purpose</div>
    <p>A United States FDA regulation governing Electronic Records, Electronic Signatures, Audit
    Trails, and User Access Controls. Organizations using computerized systems must comply with
    these requirements.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("#### ✅ ALCOA+ Principles")
st.caption("Every pharmaceutical record should be:")

alcoa_terms = ["Attributable", "Legible", "Contemporaneous", "Original", "Accurate",
               "Complete", "Consistent", "Enduring", "Available"]
alcoa_cols = st.columns(3)
for i, term in enumerate(alcoa_terms):
    alcoa_cols[i % 3].markdown(f'<div class="exl7-alcoa-chip">{term}</div>', unsafe_allow_html=True)
    if (i + 1) % 3 == 0:
        st.markdown("<div style='margin-bottom:8px;'></div>", unsafe_allow_html=True)

# ---------------------------------------------------
# Why Compliance Matters
# ---------------------------------------------------

st.subheader("⚠️ Why Compliance Matters")

st.markdown("""
<div class="exl7-risk">❌ <b>Regulatory observations</b> — Gaps identified during inspection that must be addressed.</div>
<div class="exl7-risk">❌ <b>Warning letters</b> — Formal notice of significant compliance violations.</div>
<div class="exl7-risk">❌ <b>Product recalls</b> — Products withdrawn from market due to quality or safety concerns.</div>
<div class="exl7-risk">❌ <b>Loss of public trust</b> — Confidence in the organization's products erodes.</div>
<div class="exl7-risk">❌ <b>Risks to patient safety</b> — The ultimate consequence of failed Data Integrity controls.</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Investigation Spotlight
# ---------------------------------------------------

st.subheader("🔍 Investigation Spotlight")

st.info("""
## 🕵️ Investigation Insight

Inspector Morgan reviewed the available laboratory records against applicable regulatory requirements.

The investigation confirmed:

• Original records were preserved.

• Every modification was traceable.

• Audit Trail entries remained available.

• Documentation followed approved procedures.

These controls make it possible to reconstruct laboratory events objectively and determine how the
discrepancy occurred.
""")

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl7-notebook">📌 Was the original value preserved?</div>
<div class="exl7-notebook">📌 Was the reason for the change documented?</div>
<div class="exl7-notebook">📌 Can the Audit Trail reconstruct the sequence of events?</div>
""", unsafe_allow_html=True)

st.success("""
👩‍🔬 **Maya:** Industry standards ensure that every change remains transparent, traceable, and
scientifically justified. Trustworthy records are not created by chance — they are maintained through
standardized procedures and regulatory compliance.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module7_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module7_show_completion", False):

    st.balloons()

    st.success("🎉 Compliance Inspection Notes Verified!")

    st.markdown("""
    <div class="exl7-deliverable">
        <span class="exl7-ev-badge">📂 EVIDENCE ID: E-007</span>
        <h4>📑 Compliance Inspection Notes</h4>
        <b>Inspection Date:</b> 15 June 2026<br>
        <b>Inspector:</b> Morgan<br><br>
        <b>Inspection Summary:</b><br>
        ✔ Laboratory documentation reviewed.<br>
        ✔ Audit Trail successfully reconstructed.<br>
        ✔ Original electronic record preserved.<br>
        ✔ Correction documented according to SOP.<br>
        ✔ No evidence of intentional data falsification.<br><br>
        <b>Regulatory Observation:</b><br>
        The discrepancy resulted from a documentation error that was identified and corrected before
        product release. The laboratory remained compliant because the Data Integrity controls
        functioned as intended.<br><br>
        <b>Recommendation:</b><br>
        Continue strengthening staff awareness through regular Data Integrity training.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 7 Completed

📂 Evidence Added: Compliance Inspection Notes

Investigation Progress: 7 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Investigate the computerized systems that generate, manage, and protect
pharmaceutical data throughout the laboratory workflow.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 8", use_container_width=True, type="primary"):
            st.session_state.module7_show_completion = False
            st.switch_page("pages/08_Module_8_Technology_Ecosystem.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module7_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module7_show_completion = False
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
    "👩‍🔬 Maya: Before we review the inspection findings, let's confirm your understanding of the "
    "Industry Standards that protect Data Integrity."
)

questions = [
    {
        "key": "m7_q1",
        "prompt": "1️⃣ Which regulation governs Electronic Records and Electronic Signatures?",
        "options": [
            "ISO 9001",
            "21 CFR Part 11",
            "ICH Q10",
            "GDP"
        ],
        "answer": "21 CFR Part 11",
        "hint": "Think about the U.S. FDA regulation specifically covering computerized systems, "
                "audit trails, and user access controls.",
        "explanation": "21 CFR Part 11 is the FDA regulation governing Electronic Records, Electronic "
                        "Signatures, Audit Trails, and User Access Controls for organizations using "
                        "computerized systems.",
        "why_it_matters": "This regulation is central to evaluating whether the client's electronic "
                           "laboratory systems can be trusted.",
    },
    {
        "key": "m7_q2",
        "prompt": "2️⃣ What is the primary purpose of ALCOA+ principles?",
        "options": [
            "To improve production speed",
            "To ensure pharmaceutical data is trustworthy and reliable",
            "To reduce laboratory staff",
            "To eliminate paper records"
        ],
        "answer": "To ensure pharmaceutical data is trustworthy and reliable",
        "hint": "Think about what each ALCOA+ term — Attributable, Legible, Contemporaneous, "
                "Original, Accurate — has in common.",
        "explanation": "ALCOA+ principles exist to ensure that every pharmaceutical record is "
                        "trustworthy and reliable throughout its lifecycle.",
        "why_it_matters": "ALCOA+ is the framework Excelra uses to evaluate every record examined "
                           "during this investigation.",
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
    if st.button("🔓 Unlock Compliance Inspection Notes", use_container_width=True):

        st.toast("📂 Compliance Inspection Notes added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(7)
        st.session_state.current_module = 8
        st.session_state.xp += 25

        if "Compliance Inspection Notes" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Compliance Inspection Notes")

        save_progress(st.session_state["user_id"])

        st.session_state.module7_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 8", use_container_width=True, type="primary"):
            st.switch_page("pages/08_Module_8_Technology_Ecosystem.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")
elif not all_resolved:
    st.info("Resolve both questions above to unlock today's evidence.")