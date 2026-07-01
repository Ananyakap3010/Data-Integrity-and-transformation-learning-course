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
    page_title="Module 11 – Root Cause Analysis",
    page_icon="🧩",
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

for _q in ["m11_q1", "m11_q2"]:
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

already_completed = 11 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl11-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl11-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl11-status{ color:#ff9800; font-weight:bold; }
.exl11-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl11-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl11-chain{
    display:flex;
    flex-direction:column;
    align-items:center;
    gap:4px;
    padding:10px 0;
}
.exl11-chain-step{
    background:linear-gradient(135deg,#fff0f6,#ffe8f2);
    border:1px solid #f3b8d4;
    border-radius:12px;
    padding:8px 20px;
    font-weight:700;
    color:#b0005b;
    font-size:14px;
    text-align:center;
    width:fit-content;
}
.exl11-chain-arrow{ color:#e8639f; font-size:16px; }
.exl11-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; padding:14px 0;
}
.exl11-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl11-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl11-rc-card{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:18px;
    margin-bottom:0;
}
.exl11-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl11-rc-card p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl11-risk-card{
    border-radius:16px;
    padding:16px;
    text-align:center;
    font-weight:700;
    color:#fff;
}
.exl11-risk-low{ background:linear-gradient(135deg,#8bd3a0,#5cb87c); }
.exl11-risk-medium{ background:linear-gradient(135deg,#ffcf7a,#f5a83e); }
.exl11-risk-high{ background:linear-gradient(135deg,#ff8fa3,#e0355a); }
.exl11-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl11-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl11-ev-badge{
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
<div class="exl11-hero">
<h2>🧩 Mission 11: Root Cause Analysis</h2>
<span class="exl11-status">● Preparing the Root Cause Analysis Report</span>
<hr>
<p style="color:#5a1336;">
We've completed our assessment of the client's business, processes, stakeholders, enterprise
systems, compliance, technology ecosystem, AI readiness, and data quality. Now comes the most
important question: why are these problems happening? Today we connect every investigation
finding and identify the true root causes before preparing the final client report.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(11 / 12)

st.subheader("🕒 Investigation Timeline")
timeline = """
✅ Case Assigned

✅ Investigation Briefing Complete

✅ Pharmaceutical Workflow Reviewed

✅ Investigation Terminology Learned

✅ Stakeholder Analysis Complete

✅ Data Landscape Reviewed

✅ Industry Standards Verified

✅ Technology Ecosystem Understood

✅ Data Quality Assessment

✅ AI Readiness Assessment

🟢 Root Cause Analysis In Progress

⬜ Final Case Presentation
"""
st.code(timeline)

# ---------------------------------------------------
# Data Integrity Journey
# ---------------------------------------------------

st.subheader("🧬 Data Integrity Journey")

cols = st.columns(8)

stages = [
    "Business\nOverview",
    "Generate\nData",
    "Capture\nData",
    "Review\nData",
    "Approve\nData",
    "Archive\nData",
    "Analyze\nData",
    "Patient\nSafety"
]

for i, stage in enumerate(stages):
    cols[i].success(stage)

# ---------------------------------------------------
# Maya Briefing
# ---------------------------------------------------

col_a, col_b = st.columns([1, 2])

with col_a:
    st.markdown("""
    <div class="exl11-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍🔬</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Chief Data Integrity Officer<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl11-glass">
    Outstanding work, Investigator. We've completed our assessment of the client's business,
    processes, stakeholders, enterprise systems, compliance, technology ecosystem, AI readiness,
    and data quality.
    <br><br>
    Now comes the most important question: <b>why are these problems happening?</b>
    <br><br>
    Professional investigations never begin with assumptions. They begin with objective evidence.
    Today's mission is to connect every investigation finding, identify the true root causes, and
    prepare recommendations before the final client report.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🔗", "Connect Findings", "Connect findings across every prior assessment into a single root cause narrative."),
    ("🔍", "Spot the Cause", "Distinguish an observation from its underlying root cause."),
    ("⚠️", "Evaluate Risk", "Evaluate business impact and risk for each root cause."),
    ("✅", "Recommend", "Formulate prioritized, Excelra-style recommendations."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl11-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Final Investigation Briefing")
st.video("assets/videos/Data_Journey__Lab_to_Patient 12.mp4")
st.caption("""
👩‍🔬 **Maya's Briefing** — This briefing connects every stage of the client engagement, from the
original business problem through data quality, AI readiness, and now root cause analysis.
""")

# ---------------------------------------------------
# How Every Mission Connects
# ---------------------------------------------------

st.subheader("🔗 How Every Mission Connects")

progression_steps = [
    "Business Understanding", "Process Mapping", "Terminology", "Stakeholders",
    "Enterprise Systems", "Compliance", "Digital Transformation", "Data Quality",
    "AI Readiness", "Root Cause Analysis"
]

progression_html = '<div class="exl11-chain">'
for i, step in enumerate(progression_steps):
    progression_html += f'<div class="exl11-chain-step">{step}</div>'
    if i < len(progression_steps) - 1:
        progression_html += '<div class="exl11-chain-arrow">⬇</div>'
progression_html += '</div>'

st.markdown(f'<div class="exl11-glass">{progression_html}</div>', unsafe_allow_html=True)
st.caption("Every earlier mission contributed a piece of evidence to today's analysis.")

# ---------------------------------------------------
# Final Consulting Value Chain
# ---------------------------------------------------

st.markdown("#### 📈 The Final Consulting Value Chain")

st.markdown("""
<div class="exl11-flow">
    <div class="exl11-flow-step">Business Assessment</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Data Assessment</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Risk Identification</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Root Cause Analysis</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Recommendations</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Continuous Improvement</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📖 What happens at each stage"):
    st.markdown("""
- **Business Assessment** — Understand the client's goals, processes, and stakeholders.
- **Data Assessment** — Evaluate data quality and AI readiness across enterprise systems.
- **Risk Identification** — Surface specific issues: duplicates, missing metadata, weak governance.
- **Root Cause Analysis** — Trace *why* those issues exist, not just where they appear.
- **Recommendations** — Translate root causes into prioritized, actionable improvements.
- **Continuous Improvement** — Embed monitoring so issues are caught and prevented going forward.
""")

# ---------------------------------------------------
# Root Cause Chain
# ---------------------------------------------------

st.markdown("#### 🐟 Root Cause Chain")
st.caption("Individually, these findings look unrelated. Connected, they tell one story.")

st.markdown("""
<div class="exl11-flow">
    <div class="exl11-flow-step">Poor Governance</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Inconsistent Terminology</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Incorrect Mapping</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Poor Data Quality</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Unreliable AI Predictions</div>
</div>
""", unsafe_allow_html=True)

with st.expander("🗂 Raw findings behind this chain"):
    st.markdown("""
Excelra discovered, across earlier missions:

- Duplicate scientific records
- Missing metadata
- Inconsistent terminology
- Weak data ownership
- Poor documentation
- Manual data transfers
- Missing validation rules
- Incomplete audit trails

None of these findings, alone, explains the client's unreliable AI predictions. Together, they trace
back to a single root cause: **governance was never clearly assigned**, so terminology, mapping, and
data quality all drifted independently.
""")

# ---------------------------------------------------
# Root Cause Cards (dropdowns)
# ---------------------------------------------------

st.subheader("🧩 Root Cause Cards")


def root_cause_card(icon, title, observation, cause, impact, recommendation):
    with st.expander(f"{icon}  {title}"):
        st.markdown(f"""
        <div class="exl11-rc-card">
            <div class="exl11-label">Observation</div>
            <p>{observation}</p>
            <div class="exl11-label">Root Cause</div>
            <p>{cause}</p>
            <div class="exl11-label">Business Impact</div>
            <p>{impact}</p>
            <div class="exl11-label">Recommendation</div>
            <p>{recommendation}</p>
        </div>
        """, unsafe_allow_html=True)


root_cause_card(
    "🔤", "Inconsistent Terminology",
    "Compound names are spelled and coded differently across systems.",
    "No enforced terminology standard exists across the enterprise.",
    "Records that describe the same compound fail to link, corrupting analytics.",
    "Standardize terminology with a controlled vocabulary and mapping table.",
)

root_cause_card(
    "📑", "Duplicate Records",
    "The same scientific record appears more than once, with slightly different values.",
    "No single data owner is accountable for record deduplication.",
    "Duplicate records bias AI training and inflate reported findings.",
    "Assign clear data ownership and automate deduplication checks.",
)

root_cause_card(
    "✍️", "Manual Data Transfer",
    "Values are copied between systems by hand, occasionally introducing errors.",
    "Systems are not integrated, so manual transfer is the only option.",
    "Every manual transfer is a new opportunity for a documentation error.",
    "Automate data transfer and add system-level validation rules.",
)

root_cause_card(
    "🗒️", "Weak Audit Trails",
    "It's difficult to reconstruct who changed a record and why.",
    "Audit trail capture is inconsistent across legacy systems.",
    "Investigations and regulatory inspections take longer and inspire less confidence.",
    "Strengthen audit trail capture and retention across all systems.",
)

# ---------------------------------------------------
# Risk Matrix
# ---------------------------------------------------

st.subheader("⚠️ Risk Matrix")

risk_cols = st.columns(3)

with risk_cols[0]:
    st.markdown("""
    <div class="exl11-risk-card exl11-risk-low">
        🟢 LOW RISK<br><br>
        <span style="font-weight:400;font-size:13px;">
        Example: Minor formatting inconsistencies in archived, non-critical records.
        </span>
    </div>
    """, unsafe_allow_html=True)

with risk_cols[1]:
    st.markdown("""
    <div class="exl11-risk-card exl11-risk-medium">
        🟠 MEDIUM RISK<br><br>
        <span style="font-weight:400;font-size:13px;">
        Example: Manual data transfers between active laboratory systems.
        </span>
    </div>
    """, unsafe_allow_html=True)

with risk_cols[2]:
    st.markdown("""
    <div class="exl11-risk-card exl11-risk-high">
        🔴 HIGH RISK<br><br>
        <span style="font-weight:400;font-size:13px;">
        Example: Duplicate records and weak governance feeding directly into AI-driven decisions.
        </span>
    </div>
    """, unsafe_allow_html=True)

st.caption("Excelra prioritizes recommendations that reduce High Risk findings first.")

# ---------------------------------------------------
# Recommendation Path
# ---------------------------------------------------

st.markdown("#### ✅ Recommendation Path")

st.markdown("""
<div class="exl11-flow">
    <div class="exl11-flow-step">Standardize Terminology</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Improve Governance</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Automate Validation</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Strengthen Audit Trails</div>
    <div class="exl11-flow-arrow">➜</div>
    <div class="exl11-flow-step">Improve AI Readiness</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

with st.expander("❓ What evidence supports this conclusion?"):
    st.write("Findings from the Data Quality Assessment (duplicates, missing values) and the AI "
             "Readiness Assessment (weak governance, low explainability) both point to the same "
             "underlying gap: no enforced data governance.")

with st.expander("❓ What recommendation would Excelra make?"):
    st.write("Establish clear data governance and ownership first — standardized terminology, "
             "automated validation, and stronger audit trails all depend on someone being "
             "accountable for enforcing them.")

with st.expander("❓ Which issue should be prioritized?"):
    st.write("The High Risk item: duplicate records and weak governance feeding AI-driven decisions, "
             "since it has the most direct and immediate business impact.")

st.success("""
👩‍🔬 **Maya:** The purpose of Root Cause Analysis is not to assign blame. It is to understand
*why* problems occur, explain that using evidence, and recommend improvements that address the
true source of risk.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module11_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module11_show_completion", False):

    st.balloons()

    st.success("🎉 Root Cause Analysis Report Verified!")

    st.markdown("""
    <div class="exl11-deliverable">
        <span class="exl11-ev-badge">📂 EVIDENCE ID: E-011</span>
        <h4>🧩 Root Cause Analysis Report</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        You have connected every finding from this engagement into a single root cause narrative
        and prepared recommendations that address the actual source of the client's Data Integrity
        and AI challenges — not just its symptoms.
        <br><br>
        <b>Key Finding:</b><br>
        Duplicate records, inconsistent terminology, manual transfers, and incomplete audit trails
        all trace back to a single root cause: data governance was never clearly assigned. Fixing
        individual symptoms without addressing governance would leave the client vulnerable to the
        same issues recurring after cleanup.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 11 Completed

📂 Evidence Added: Root Cause Analysis Report

Investigation Progress: 11 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Final Mission: Present the complete investigation to Inspector Morgan, defend your conclusions,
and officially close Case NC-014.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 12", use_container_width=True, type="primary"):
            st.session_state.module11_show_completion = False
            st.switch_page("pages/12_Module_12_References.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module11_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module11_show_completion = False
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
    "👩‍🔬 Maya: Before Inspector Morgan updates the case file, apply what you've learned."
)

questions = [
    {
        "key": "m11_q1",
        "prompt": "1️⃣ A client experiences inconsistent AI predictions because of duplicate records, "
                  "weak governance, and manual transformations. Which recommendation should Excelra "
                  "prioritize first?",
        "options": [
            "Upgrade the AI model's algorithm",
            "Establish clear data governance and ownership before addressing downstream symptoms",
            "Increase the size of the training dataset",
            "Purchase additional cloud storage"
        ],
        "answer": "Establish clear data governance and ownership before addressing downstream symptoms",
        "hint": "Trace the chain backwards — which finding sits at the start of the root cause chain?",
        "explanation": "Duplicate records, inconsistent terminology, and manual transfers are all "
                        "symptoms of the same root cause: no one is accountable for the data. Fixing "
                        "governance first prevents the same problems from recurring after cleanup.",
        "why_it_matters": "This is the core recommendation Excelra will make in the Root Cause "
                           "Analysis Report for this client.",
    },
    {
        "key": "m11_q2",
        "prompt": "2️⃣ Why does Excelra connect findings across modules into a single root cause "
                  "narrative, instead of listing each issue individually?",
        "options": [
            "Individual issues are less important than the total count of issues",
            "Connected findings reveal a shared underlying cause, which is what a real fix must target",
            "It makes the final report shorter",
            "Clients prefer diagrams over text"
        ],
        "answer": "Connected findings reveal a shared underlying cause, which is what a real fix must target",
        "hint": "Think about the difference between treating symptoms and treating the actual cause.",
        "explanation": "Treating each finding in isolation leads to isolated fixes that don't address "
                        "why the problems keep happening. Connecting findings surfaces the true root "
                        "cause, so Excelra's recommendation actually prevents recurrence.",
        "why_it_matters": "This is why the Root Cause Chain connects every prior mission's findings "
                           "into one narrative instead of a list of unrelated observations.",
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
    if st.button("🔓 Unlock Root Cause Analysis Report", use_container_width=True):

        st.toast("📂 Root Cause Analysis Report added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(11)
        st.session_state.current_module = 12
        st.session_state.xp += 25

        if "Root Cause Analysis Report" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Root Cause Analysis Report")

        save_progress(st.session_state["user_id"])

        st.session_state.module11_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 12", use_container_width=True, type="primary"):
            st.switch_page("pages/12_Module_12_References.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")
elif not all_resolved:
    st.info("Resolve both questions above to unlock today's deliverable.")