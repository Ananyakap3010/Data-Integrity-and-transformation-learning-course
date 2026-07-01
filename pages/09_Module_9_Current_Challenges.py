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
    page_title="Module 9 – Data Quality Assessment",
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

for _q in ["m9_q1", "m9_q2"]:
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

already_completed = 9 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl9-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl9-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl9-status{ color:green; font-weight:bold; }
.exl9-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl9-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl9-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl9-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl9-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl9-score-card{
    background:rgba(255,255,255,0.6);
    border:2px solid #f8bfd7;
    border-radius:16px;
    padding:16px;
    text-align:center;
    box-shadow:0 3px 10px rgba(176,0,91,0.07);
}
.exl9-score-value{ font-size:30px; font-weight:800; color:#b0005b; }
.exl9-score-label{ font-weight:600; color:#6b0040; margin-top:4px; }
.exl9-score-bar-bg{
    background:#ffe0ec;
    border-radius:8px;
    height:8px;
    margin-top:10px;
    overflow:hidden;
}
.exl9-score-bar-fill{
    height:8px;
    border-radius:8px;
    background:linear-gradient(90deg,#ff6fa5,#b0005b);
}
.exl9-concept-card{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:18px;
    margin-bottom:14px;
}
.exl9-concept-card .exl9-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl9-concept-card p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl9-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.6deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl9-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl9-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl9-ev-badge{
    display:inline-block;
    background:#e8639f;
    color:#fff;
    font-size:0.75rem;
    font-weight:700;
    padding:3px 10px;
    border-radius:999px;
    margin-bottom:10px;
}
.exl9-badge-block{
    background:linear-gradient(135deg,#fff0f7,#ffe0ef);
    border:2px solid #b0005b;
    border-radius:18px;
    padding:24px;
    text-align:center;
    margin:16px 0;
}
.exl9-badge-icon{ font-size:3rem; }
.exl9-badge-name{ color:#b0005b; font-weight:700; font-size:1.2rem; margin-top:6px; }
.exl9-badge-desc{ color:#5a1336; font-size:0.88rem; margin-top:4px; }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Hero
# ---------------------------------------------------

st.markdown("""
<div class="exl9-hero">
<h2>🕵️ Mission 9: Data Quality Assessment</h2>
<span class="exl9-status">● Investigation Active — Case NC-014</span>
<hr>
<p style="color:#5a1336;">
Before identifying the root cause of the discrepancy, Excelra must evaluate the quality of
the client's enterprise datasets. Poor data quality can quietly distort analytics, AI models,
and regulatory reporting — long before anyone notices a problem.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP or badges will be awarded.")

st.progress(9 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
✅ Engagement Kickoff Complete

✅ Business Understanding Complete

✅ Process Discovery Complete

✅ Terminology Foundation Complete

✅ Stakeholder Discovery Complete

✅ Enterprise Data Landscape Mapped

✅ Compliance Assessment Complete

✅ Digital Transformation & Technology Assessment Complete

🟢 Data Quality Assessment In Progress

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
    <div class="exl9-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl9-glass">
    We've assessed the business, processes, stakeholders, systems, compliance, and technology.
    <br><br>
    Before we identify the root cause, we must evaluate the quality of the client's data.
    <br><br>
    Excelra has received multiple enterprise datasets. Initial observations reveal duplicate
    records, missing values, inconsistent formats, invalid mappings, and conflicting metadata.
    <br><br>
    Today's mission is to perform a comprehensive Data Quality Assessment and determine whether
    the client's data is reliable enough for analytics and AI.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Client Scenario
# ---------------------------------------------------

st.subheader("🗒️ Client Scenario")

st.markdown("""
<div class="exl9-glass">
<b style="color:#b0005b;">What Excelra found in the client's datasets:</b>
<p style="font-size:0.88rem;color:#5a1336;margin-top:8px;">
Duplicate molecule identifiers, missing target-organism metadata, inconsistent formats, and
conflicting values across systems. Downstream, an AI model begins associating incorrect
biological targets with certain compounds.
<br><br>
Maya to the team: <i>"The AI isn't failing. It's learning from inconsistent data."</i>
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Data Integrity Journey
# ---------------------------------------------------

st.markdown("#### 🧬 Data Integrity Journey")

st.markdown("""
<div class="exl9-flow">
    <div class="exl9-flow-step">Business Overview</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Generate Data</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Capture Data</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Review Data</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Approve Data</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Archive Data</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Analyze Data</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Patient Safety</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Today's Mission")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("📏", "Quality Dimensions", "Identify the core Data Quality dimensions Excelra assesses."),
    ("🔍", "Recognize Issues", "See how duplicates and missing values arise in enterprise datasets."),
    ("🤖", "AI Impact", "Explain how poor data quality propagates into flawed AI and business decisions."),
    ("🔗", "Value Chain", "Understand the Data Quality Value Chain, from raw data to trusted decisions."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl9-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Pharma_Digital_Ecosystem 9.mp4")
st.caption("""
👩‍💼 **Maya's Briefing** — This briefing explores how Excelra profiles, validates, and cleanses
enterprise datasets before they are trusted for analytics, AI, and regulatory use.
""")

# ---------------------------------------------------
# Data Quality Value Chain
# ---------------------------------------------------

st.subheader("🔗 The Data Quality Value Chain")

st.markdown("""
<div class="exl9-flow">
    <div class="exl9-flow-step">Raw Scientific Data</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Data Profiling</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Quality Validation</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Data Cleansing</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Standardization</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Approved Dataset</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Analytics & AI</div>
    <div class="exl9-flow-arrow">➜</div>
    <div class="exl9-flow-step">Business Decisions</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📖  Why each stage matters"):
    st.markdown("""
- **Raw Scientific Data** — Instrument output, notebooks, and system exports, before any review.
- **Data Profiling** — Excelra scans the dataset to surface duplicates, gaps, and format inconsistencies.
- **Quality Validation** — Records are checked against defined rules for accuracy and validity.
- **Data Cleansing** — Errors, duplicates, and invalid mappings are corrected or flagged.
- **Standardization** — Formats, units, and metadata are aligned across systems.
- **Approved Dataset** — Only data that passes quality checks moves forward.
- **Analytics & AI** — Trusted data is used to train models and generate insights.
- **Business Decisions** — Leadership and regulators rely on the resulting outputs.
""")

# ---------------------------------------------------
# Data Quality Dashboard
# ---------------------------------------------------

st.subheader("📊 Data Quality Dashboard — Client Dataset Snapshot")

dimensions = [
    ("Accuracy", 72),
    ("Completeness", 61),
    ("Consistency", 58),
    ("Validity", 80),
    ("Uniqueness", 47),
    ("Timeliness", 88),
]

score_cols = st.columns(6)
for col, (name, score) in zip(score_cols, dimensions):
    col.markdown(f"""
    <div class="exl9-score-card">
        <div class="exl9-score-value">{score}%</div>
        <div class="exl9-score-label">{name}</div>
        <div class="exl9-score-bar-bg">
            <div class="exl9-score-bar-fill" style="width:{score}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.caption("Excelra profiling results before cleansing — low Uniqueness and Consistency scores are the "
           "first clues in this investigation.")

# ---------------------------------------------------
# Data Quality Dimensions
# ---------------------------------------------------

st.subheader("🔁 Explore Key Concepts")


def concept_card(icon, name, definition, example, excelra_view):
    with st.expander(f"{icon}  {name}"):
        st.markdown(f"""
        <div class="exl9-concept-card" style="margin-bottom:0;">
            <div class="exl9-label">Definition</div>
            <p>{definition}</p>
            <div class="exl9-label">Real-World Example</div>
            <p>{example}</p>
            <div class="exl9-label">Excelra Perspective</div>
            <p>{excelra_view}</p>
        </div>
        """, unsafe_allow_html=True)


concept_card(
    "🧩", "Completeness",
    "Are all required data fields present, with no missing values?",
    "A clinical dataset missing patient IDs for 15% of records.",
    "Excelra flags missing critical fields before data ever reaches analytics.",
)

concept_card(
    "🔗", "Consistency",
    "Does the same data agree across every system it appears in?",
    "A compound's molecular weight differs between the LIMS and the ELN.",
    "AI models trained on inconsistent values learn the wrong patterns.",
)

concept_card(
    "🆔", "Uniqueness",
    "Does each real-world record appear only once in the dataset?",
    "The same molecule identifier duplicated across three source files.",
    "Duplicate records can silently inflate or bias AI training data.",
)

concept_card(
    "✅", "Validity",
    "Does data conform to the required format, type, or range?",
    "A date field storing text instead of a valid date.",
    "Invalid values often fail silently until a model or report breaks.",
)

# ---------------------------------------------------
# Case Study — Before vs After
# ---------------------------------------------------

st.subheader("🧪 Investigation Scenario: The Molecule Mapping Case")

with st.expander("📂  Open Case File"):
    st.markdown("""
Excelra discovers that multiple datasets contain **duplicate molecule identifiers** and
**incomplete metadata**. Downstream, an AI model begins associating incorrect biological
targets with certain compounds.

> 👩‍💼 **Maya:** "The AI isn't failing. It's learning from inconsistent data."
""")

    before_col, after_col = st.columns(2)
    with before_col:
        st.markdown("""
<div class="exl9-glass">
<b>🔴 Before Data Quality Assessment</b><br><br>
• Duplicate molecule IDs across 3 systems<br>
• Missing target-organism metadata<br>
• AI links compounds to the wrong biological targets
</div>
""", unsafe_allow_html=True)
    with after_col:
        st.markdown("""
<div class="exl9-glass">
<b>🟢 After Data Quality Assessment</b><br><br>
• Duplicate IDs merged into a single trusted record<br>
• Metadata gaps profiled and completed<br>
• AI predictions align with verified biological targets
</div>
""", unsafe_allow_html=True)

    st.caption("Improving AI outcomes begins with improving the data the AI learns from.")

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

with st.expander("❓  Why are duplicate records dangerous?"):
    st.write("They can bias analytics and AI models by over-representing certain records, "
             "and can cause conflicting conclusions if different duplicates disagree.")

with st.expander("❓  How can missing metadata affect AI?"):
    st.write("Without context like units, timestamps, or source systems, an AI model may "
             "misinterpret a value or fail to generalize correctly across the dataset.")

with st.expander("❓  Which quality issue should be fixed first?"):
    st.write("Generally, uniqueness and validity issues are resolved before consistency and "
             "standardization, since duplicate or invalid records distort every later step.")

st.success("""
👩‍💼 **Maya:** Personnel and processes were compliant, regulatory procedures were followed,
and the AI model itself was functioning as designed. But upstream Data Quality issues —
duplicate records, missing metadata, and inconsistent formats — were traced directly to
the AI's incorrect target associations.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module9_show_completion is True.
# XP and Badge are NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module9_show_completion", False):

    st.balloons()

    st.success("🎉 Data Quality Assessment Report Verified!")

    st.markdown("""
    <div class="exl9-deliverable">
        <span class="exl9-ev-badge">📂 EVIDENCE ID: E-009</span>
        <h4>📊 Data Quality Assessment Report</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        <b>Key Finding:</b><br>
        Client datasets contained duplicate molecule identifiers, missing metadata, and format
        inconsistencies that were traced back to Data Quality dimensions rather than intentional
        misconduct.
        <br><br>
        <b>Why It Matters:</b><br>
        The AI model's incorrect biological-target associations were a downstream symptom of
        upstream data quality issues — not a flaw in the AI itself.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="exl9-badge-block">
        <div class="exl9-badge-icon">🥇</div>
        <div class="exl9-badge-name">Badge 3 Unlocked — Compliance Specialist</div>
        <div class="exl9-badge-desc">
        Awarded for completing the Data Quality Assessment mission.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 9 Completed

📂 Evidence Added: Data Quality Assessment Report

🥇 Badge 3 Earned: Compliance Specialist

Investigation Progress: 9 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Explore how Digital Transformation, Automation, Data Engineering, and Artificial Intelligence help Excelra reduce these data quality risks going forward.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 10", use_container_width=True, type="primary"):
            st.session_state.module9_show_completion = False
            st.switch_page("pages/10_Module_10_Data_Engineering_AI.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module9_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module9_show_completion = False
            st.rerun()

    st.stop()

# ---------------------------------------------------
# 🔐 EVIDENCE VERIFICATION
# 2 questions — 2-attempt hint → reveal.
# XP and Badge are ONLY awarded inside the unlock button block below,
# and only when already_completed is False.
# ---------------------------------------------------

st.subheader("🔐 Evidence Verification")

st.caption(
    "👩‍💼 Maya: Before I add the Data Quality Assessment Report to your case file, apply what you've learned."
)

questions = [
    {
        "key": "m9_q1",
        "prompt": "1️⃣ Which data quality dimension is most impacted when the same molecule "
                  "record appears multiple times in a dataset?",
        "options": ["Uniqueness", "Timeliness", "Validity", "Accuracy"],
        "answer": "Uniqueness",
        "hint": "Think about what happens when identical records exist more than once.",
        "explanation": "Uniqueness measures whether each real-world record appears only once. Duplicate molecule records violate this dimension directly, and can bias downstream analytics or AI training.",
        "why_it_matters": "This is exactly the pattern Excelra found in the client's molecule datasets — duplicate identifiers distorting AI training data.",
    },
    {
        "key": "m9_q2",
        "prompt": "2️⃣ Why does inconsistent metadata cause an AI model to associate incorrect "
                  "biological targets with compounds?",
        "options": [
            "Because the AI lacks sufficient computing power",
            "Because the AI learns patterns from the data it is given, including its inconsistencies",
            "Because the AI ignores metadata entirely",
            "Because the model is outdated",
        ],
        "answer": "Because the AI learns patterns from the data it is given, including its inconsistencies",
        "hint": "Consider what an AI model actually learns from — the data itself.",
        "explanation": "AI models learn statistical patterns directly from training data. If metadata is inconsistent or conflicting, the model learns those inconsistencies as if they were valid patterns, producing unreliable predictions.",
        "why_it_matters": "This is exactly the situation Excelra investigates during a Data Quality Assessment — the AI wasn't broken, the data feeding it was.",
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
# XP and Badge awarded ONCE only.
# ---------------------------------------------------

if all_resolved and not already_completed:
    if st.button("🔓 Unlock Data Quality Assessment Report", use_container_width=True):

        st.toast("📂 Data Quality Assessment Report added to your case file.")
        st.toast("⭐ +25 XP Earned")
        st.toast("🥇 Badge 3 — Compliance Specialist Unlocked!")

        # --- XP and Badge awarded ONCE only ---
        st.session_state.completed_modules.append(9)
        st.session_state.current_module = 10
        st.session_state.xp += 25

        if "Compliance Specialist" not in st.session_state.badges:
            st.session_state.badges.append("Compliance Specialist")

        if "Data Quality Assessment Report" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Data Quality Assessment Report")

        save_progress(st.session_state["user_id"])

        st.session_state.module9_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP or badges will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 10", use_container_width=True, type="primary"):
            st.switch_page("pages/10_Module_10_Data_Engineering_AI.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")