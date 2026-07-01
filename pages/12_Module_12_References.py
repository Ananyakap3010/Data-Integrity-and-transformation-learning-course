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
    page_title="Module 12 – Final Client Assessment",
    page_icon="🏆",
    layout="wide"
)

load_theme()

# ---------------------------------------------------
# Session Defaults (existing schema preserved)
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

if "certificate_unlocked" not in st.session_state:
    st.session_state.certificate_unlocked = False

# ---------------------------------------------------
# Per-question attempt state — initialised once only
# ---------------------------------------------------

QIDS = ["q1", "q2", "q3", "q4", "q5"]

for _qid in QIDS:
    if f"m12_{_qid}_attempts" not in st.session_state:
        st.session_state[f"m12_{_qid}_attempts"] = 0
    if f"m12_{_qid}_correct" not in st.session_state:
        st.session_state[f"m12_{_qid}_correct"] = False
    if f"m12_{_qid}_reveal" not in st.session_state:
        st.session_state[f"m12_{_qid}_reveal"] = False

if "module12_show_completion" not in st.session_state:
    st.session_state.module12_show_completion = False

# ---------------------------------------------------
# Completion guard — evaluated ONCE at top
# XP is NEVER awarded anywhere else in this file
# ---------------------------------------------------

already_completed = 12 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared Styles
# ---------------------------------------------------

st.markdown("""
<style>
.m12-hero {
    background: linear-gradient(135deg, #ffe8f2 0%, #fff8fc 60%, #ffeef6 100%);
    padding: 38px 34px;
    border-radius: 22px;
    border: 1px solid #f8bfd7;
    margin-bottom: 22px;
    box-shadow: 0 8px 24px rgba(176,0,91,0.08);
}
.m12-hero h2 { color: #b0005b; margin-bottom: 4px; }
.m12-status { color: #16a34a; font-weight: bold; }
.m12-glass {
    background: rgba(255,255,255,0.55);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(248,191,215,0.8);
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 14px;
    transition: transform .15s ease, box-shadow .15s ease;
}
.m12-glass:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 22px rgba(176,0,91,0.12);
}
.m12-chain {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    padding: 10px 0;
}
.m12-chain-step {
    background: linear-gradient(135deg, #fff0f6, #ffe8f2);
    border: 1px solid #f3b8d4;
    border-radius: 12px;
    padding: 8px 20px;
    font-weight: 700;
    color: #b0005b;
    font-size: 14px;
    text-align: center;
    width: fit-content;
}
.m12-chain-arrow { color: #e8639f; font-size: 16px; }
.m12-flow {
    display: flex; align-items: center; flex-wrap: wrap; gap: 6px; padding: 14px 0;
}
.m12-flow-step {
    background: linear-gradient(135deg, #fff, #fff0f7);
    border: 1px solid #f3b8d4;
    border-radius: 14px;
    padding: 10px 16px;
    font-weight: 600;
    color: #b0005b;
    font-size: 0.82rem;
    white-space: nowrap;
}
.m12-flow-arrow { color: #e8639f; font-weight: bold; }
.m12-exec-card {
    background: rgba(255,255,255,0.6);
    border: 1px solid #f3b8d4;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
    font-size: 13px;
    color: #4a0028;
}
.m12-exec-card b { color: #b0005b; }
.m12-deliverable {
    background: rgba(255,255,255,0.6);
    border: 2px solid #f8bfd7;
    border-radius: 14px;
    padding: 12px 14px;
    font-weight: 600;
    color: #6b0040;
    font-size: 13px;
    text-align: center;
    margin-bottom: 10px;
}
.m12-badge-box {
    text-align: center;
    background: linear-gradient(135deg, #fff0f6, #ffe8f2);
    border: 3px solid #f8bfd7;
    border-radius: 22px;
    padding: 34px;
}
.m12-cert-box {
    text-align: center;
    background: linear-gradient(135deg, #fffdf7, #fff8ec);
    border: 3px double #d4af37;
    border-radius: 22px;
    padding: 30px;
    margin-top: 12px;
}
.m12-final-deliverable {
    background: linear-gradient(135deg, #fff7fb, #ffeaf3);
    border: 2px solid #e8639f;
    border-radius: 18px;
    padding: 24px;
    margin-top: 10px;
}
.m12-final-deliverable h4 { color: #b0005b; margin-bottom: 6px; }
.m12-ev-badge {
    display: inline-block;
    background: #e8639f;
    color: #fff;
    font-size: 0.75rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Hero
# ---------------------------------------------------

st.markdown("""
<div class="m12-hero">
<h2>🏆 Mission 12: Final Client Assessment</h2>
<span class="m12-status">● Presenting to the Client</span>
<hr>
<p style="color:#5a1336;">
Congratulations on completing every phase of the engagement. Together we've understood the client's
business, mapped its data ecosystem, assessed compliance, evaluated data quality, reviewed AI readiness,
and identified the root causes behind the Data Integrity issues. Now it's time to present our findings
to the client and deliver the Final Data Integrity & AI-Readiness Assessment.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(12 / 12)

# ---------------------------------------------------
# Engagement Timeline
# ---------------------------------------------------

st.subheader("🕒 Engagement Timeline")

timeline = """
✅ Client Engaged

✅ Business Understood

✅ Process Mapped

✅ Terminology Standardized

✅ Stakeholders Identified

✅ Enterprise Systems Reviewed

✅ Compliance Assessed

✅ Digital Transformation Explored

✅ Data Quality Assessed

✅ AI Readiness Assessed

✅ Root Causes Identified

🟢 Final Client Assessment In Progress
"""

st.code(timeline)

# ---------------------------------------------------
# Data Integrity Journey
# ---------------------------------------------------

st.subheader("🧬 Data Integrity Journey")

cols = st.columns(8)
stages = [
    "Business\nOverview", "Generate\nData", "Capture\nData", "Review\nData",
    "Approve\nData", "Archive\nData", "Analyze\nData", "Patient\nSafety"
]
for i, stage in enumerate(stages):
    cols[i].success(stage)

# ---------------------------------------------------
# Maya Briefing
# ---------------------------------------------------

col_a, col_b = st.columns([1, 2])

with col_a:
    st.markdown("""
    <div class="m12-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍🔬</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Chief Data Integrity Officer<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="m12-glass">
    Congratulations on completing every phase of the engagement.
    <br><br>
    Together we've understood the client's business, mapped its data ecosystem, assessed compliance,
    evaluated data quality, reviewed AI readiness, and identified the root causes behind the client's
    Data Integrity issues.
    <br><br>
    As an Excelra consultant, your role is not just to identify problems — it's to communicate
    <b>practical recommendations</b> that help the client build a trusted, AI-ready data ecosystem.
    <br><br>
    Today's mission is to complete the <b>Final Data Integrity Assessment</b> and present it to the client.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🔗", "Connect Everything", "Connect concepts from every module into one client-ready assessment."),
    ("⚠️", "Identify Risks", "Recognize Data Integrity and AI-readiness risks in a realistic scenario."),
    ("✅", "Recommend", "Recommend practical, prioritized improvements for the client."),
    ("🏆", "Think Like Excelra", "Think and communicate like an Excelra consultant."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="m12-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Final Engagement Briefing")
st.video("assets/videos/Data_Journey__Lab_to_Patient 12.mp4")
st.caption("""
👩‍🔬 **Maya's Briefing** — This final briefing revisits the complete engagement, connecting every
deliverable into the assessment you're about to present to the client.
""")

# ---------------------------------------------------
# How Every Mission Connects
# ---------------------------------------------------

st.subheader("🔗 How Every Mission Connects")

workflow_steps = [
    "Business Understanding", "Process Mapping", "Terminology Standardization",
    "Stakeholder Analysis", "Enterprise Systems Review", "Compliance Assessment",
    "Digital Transformation", "Data Quality Assessment", "AI Readiness",
    "Root Cause Analysis", "Final Recommendations"
]

wf_html = '<div class="m12-chain">'
for i, step in enumerate(workflow_steps):
    wf_html += f'<div class="m12-chain-step">{step}</div>'
    if i < len(workflow_steps) - 1:
        wf_html += '<div class="m12-chain-arrow">⬇</div>'
wf_html += '</div>'

st.markdown(f'<div class="m12-glass">{wf_html}</div>', unsafe_allow_html=True)
st.caption("Every module you completed contributed directly to this final assessment.")

# ---------------------------------------------------
# Final Consulting Value Chain
# ---------------------------------------------------

st.markdown("#### 📈 The Final Consulting Value Chain")

st.markdown("""
<div class="m12-flow">
    <div class="m12-flow-step">Business Assessment</div>
    <div class="m12-flow-arrow">➜</div>
    <div class="m12-flow-step">Data Assessment</div>
    <div class="m12-flow-arrow">➜</div>
    <div class="m12-flow-step">Risk Identification</div>
    <div class="m12-flow-arrow">➜</div>
    <div class="m12-flow-step">Root Cause Analysis</div>
    <div class="m12-flow-arrow">➜</div>
    <div class="m12-flow-step">Recommendations</div>
    <div class="m12-flow-arrow">➜</div>
    <div class="m12-flow-step">Continuous Improvement</div>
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
# Engagement Deliverables Review
# ---------------------------------------------------

st.subheader("🗂 Engagement Deliverables")
st.caption("Every artifact below was produced during this engagement and now supports your final assessment.")

deliverables = [
    "📋 Client Engagement Brief",
    "🗂 Business Understanding Document",
    "🔄 End-to-End Process Map",
    "📖 Standardized Data Dictionary",
    "👥 Stakeholder Responsibility Matrix",
    "🗺 Enterprise Data Landscape",
    "📋 Compliance Assessment Report",
    "⚙ Digital Transformation Assessment",
    "📊 Data Quality Assessment Report",
    "🤖 AI Readiness Assessment",
    "🔍 Root Cause Analysis Report",
]

d_cols = st.columns(4)
for i, item in enumerate(deliverables):
    d_cols[i % 4].markdown(f'<div class="m12-deliverable">{item}</div>', unsafe_allow_html=True)

# ---------------------------------------------------
# Executive Summary Cards
# ---------------------------------------------------

st.subheader("📌 Executive Summary")

exec_cols = st.columns(3)

with exec_cols[0]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>🏢 Business Understanding</b><br><br>
    The client's laboratory workflow, stakeholders, and enterprise systems were mapped and validated
    against industry standards.
    </div>
    """, unsafe_allow_html=True)

with exec_cols[1]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>📊 Data &amp; AI Readiness</b><br><br>
    Data quality profiling and AI readiness scoring revealed strong human oversight but weak governance,
    consistency, and explainability.
    </div>
    """, unsafe_allow_html=True)

with exec_cols[2]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>🧩 Root Cause</b><br><br>
    Every symptom — duplicates, inconsistent terminology, manual transfers — traced back to one cause:
    data governance was never clearly assigned.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Final Recommendations
# ---------------------------------------------------

st.subheader("✅ Final Recommendations")

rec_cols = st.columns(2)

with rec_cols[0]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>1. Establish Data Governance</b><br>
    Assign clear data ownership and accountability across systems.<br><br>
    <b>2. Standardize Terminology</b><br>
    Introduce a controlled vocabulary and mapping table across all systems.
    </div>
    """, unsafe_allow_html=True)

with rec_cols[1]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>3. Automate Validation &amp; Audit Trails</b><br>
    Reduce manual transfers and strengthen traceability.<br><br>
    <b>4. Improve AI Explainability</b><br>
    Ensure every AI-driven recommendation can be traced back to its evidence before scaling deployment.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Final Business Scenario
# ---------------------------------------------------

st.subheader("🧪 Final Client Scenario")

with st.expander("📂 Open Final Case File"):
    st.markdown("""
A pharmaceutical client reports: **duplicate records, missing metadata, weak governance, manual
spreadsheet transfers, missing audit trails, and inconsistent terminology.**

The client wants to deploy AI to accelerate research decisions.

> 👩‍🔬 **Maya:** "Before we talk about AI, we need to talk about governance. Every issue on this list
> traces back to the same root cause."

**Consider:**

- Which issue should be addressed first?
- Which Excelra methodology applies — Data Quality Assessment, AI Readiness Assessment, or Root
  Cause Analysis?
- Which deliverables from this engagement support your recommendation?
""")

# ---------------------------------------------------
# Business Impact Cards
# ---------------------------------------------------

st.subheader("💡 Business Impact of Getting This Right")

impact_cols = st.columns(3)

with impact_cols[0]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>Before</b><br><br>
    Duplicate, ungoverned data feeding AI models with no traceability.
    </div>
    """, unsafe_allow_html=True)

with impact_cols[1]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>After</b><br><br>
    Governed, standardized, auditable data supporting explainable AI decisions.
    </div>
    """, unsafe_allow_html=True)

with impact_cols[2]:
    st.markdown("""
    <div class="m12-exec-card">
    <b>Result</b><br><br>
    Faster research, stronger regulatory confidence, and better patient outcomes.
    </div>
    """, unsafe_allow_html=True)

st.success("""
👩‍🔬 **Maya:** The purpose of the Final Assessment is not just to summarize findings — it's to
communicate a clear, evidence-based path forward so the client can build a trusted, AI-ready
data foundation.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# ---------------------------------------------------

if st.session_state.get("module12_show_completion", False):

    st.balloons()

    st.success("🎉 Final Client Assessment Presented Successfully!")

    st.markdown("""
    <div class="m12-final-deliverable">
        <span class="m12-ev-badge">📂 EVIDENCE ID: E-012</span>
        <h4>🏆 Final Data Integrity Assessment Report</h4>
        <b>Deliverable Status:</b> ✅ Presented to Client<br><br>
        You have successfully completed the Excelra consulting engagement by analyzing the client's
        business, assessing the enterprise data ecosystem, identifying Data Integrity risks, evaluating
        AI readiness, and preparing professional recommendations to improve trust, governance, compliance,
        and digital transformation.
        <br><br>
        <b>Key Finding:</b><br>
        Every symptom — duplicates, inconsistent terminology, manual transfers, missing audit trails —
        traces back to a single root cause: data governance was never clearly assigned. Excelra's
        recommendations address the true source of risk, not just its symptoms.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="m12-badge-box">
        <div style="font-size:66px;">🏆</div>
        <h2 style="color:#b0005b;">Excelra Master Investigator</h2>
        <p>Awarded for completing the full Excelra Data Integrity &amp; AI Readiness engagement.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.certificate_unlocked:
        st.markdown("""
        <div class="m12-cert-box">
            <h3 style="color:#b0005b;">📜 Certificate Unlocked</h3>
            <p>Your Excelra Data Integrity &amp; Digital Transformation certificate is ready.</p>
        </div>
        """, unsafe_allow_html=True)

    st.success("""
✔ Mission 12 Completed

📂 Evidence Added: Final Data Integrity Assessment Report

Investigation Progress: 12 / 12 Evidence Collected

⭐ +100 XP Awarded

🏅 Badge Earned: Excelra Master Investigator

📜 Certificate Unlocked
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("📜 Generate Certificate", use_container_width=True, type="primary"):
            st.session_state.module12_show_completion = False
            st.switch_page("pages/14_Certificate.py")
    with c2:
        if st.button("📝 Final Assessment", use_container_width=True):
            st.session_state.module12_show_completion = False
            st.switch_page("pages/13_Final_Assessment.py")
    with c3:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module12_show_completion = False
            st.switch_page("pages/00_Dashboard.py")

    st.stop()

# ---------------------------------------------------
# 🔐 EVIDENCE VERIFICATION
# 5 questions — 2-attempt hint → reveal.
# XP is ONLY awarded inside the unlock button block below,
# and only when already_completed is False.
# ---------------------------------------------------

st.subheader("🔐 Final Evidence Verification")

st.caption(
    "👩‍🔬 Maya: Before presenting to the client, apply everything you've learned across this engagement."
)

QUESTIONS = [
    {
        "key": "q1",
        "prompt": "1️⃣ A client wants to deploy AI while their datasets contain duplicate records, "
                  "inconsistent terminology, and weak governance. What should Excelra recommend before "
                  "AI deployment?",
        "options": [
            "Deploy the AI model and fix data issues afterward",
            "Establish governance and resolve data quality issues before deploying AI",
            "Skip AI deployment entirely and only use manual analysis",
            "Purchase a more powerful AI model"
        ],
        "answer": "Establish governance and resolve data quality issues before deploying AI",
        "hint": "Which comes first in the AI Readiness Value Chain — trusted data, or the model?",
        "explanation": "AI is only as reliable as the data behind it. Deploying on ungoverned, "
                        "inconsistent data would scale existing errors rather than solve them.",
        "why_it_matters": "This is the core recommendation Excelra will make in the Final Assessment "
                           "Report for this client.",
    },
    {
        "key": "q2",
        "prompt": "2️⃣ Of the client's reported issues — duplicates, missing metadata, weak governance, "
                  "manual transfers, missing audit trails, inconsistent terminology — which should be "
                  "prioritized first, and why?",
        "options": [
            "Missing audit trails, because they are the most visible to regulators",
            "Weak governance, because it is the root cause the other issues trace back to",
            "Manual transfers, because they take the most staff time",
            "Inconsistent terminology, because it is the easiest to fix"
        ],
        "answer": "Weak governance, because it is the root cause the other issues trace back to",
        "hint": "Think back to the Root Cause Chain — what sits at the very start of it?",
        "explanation": "Duplicates, inconsistent terminology, and manual transfers are all downstream "
                        "symptoms of the same root cause: no one is accountable for the data. Fixing "
                        "governance first prevents these symptoms from recurring.",
        "why_it_matters": "This is why the Root Cause Chain connects every prior mission's findings "
                           "into one narrative instead of a list of unrelated observations.",
    },
    {
        "key": "q3",
        "prompt": "3️⃣ Which pair of deliverables from this engagement most directly supports a "
                  "recommendation to improve AI trustworthiness?",
        "options": [
            "Client Engagement Brief and Process Map",
            "Data Quality Assessment Report and AI Readiness Assessment",
            "Stakeholder Responsibility Matrix and Enterprise Data Landscape",
            "Business Understanding Document and Compliance Assessment Report"
        ],
        "answer": "Data Quality Assessment Report and AI Readiness Assessment",
        "hint": "Which two reports directly scored the data and the AI-readiness dimensions?",
        "explanation": "The Data Quality Assessment Report and AI Readiness Assessment directly measured "
                        "the dimensions — accuracy, consistency, governance, explainability — that "
                        "determine whether AI outputs can be trusted.",
        "why_it_matters": "These two reports form the evidence base for the Final Recommendations section "
                           "of the client presentation.",
    },
    {
        "key": "q4",
        "prompt": "4️⃣ Which corrective action would best reduce similar Data Integrity risks going "
                  "forward?",
        "options": [
            "Increase manual paperwork",
            "Reduce Quality Reviews",
            "Expand electronic documentation, automated validation, and AI-assisted verification",
            "Remove Audit Trails to simplify systems"
        ],
        "answer": "Expand electronic documentation, automated validation, and AI-assisted verification",
        "hint": "Which option reduces manual, error-prone steps instead of adding them?",
        "explanation": "Automation and AI-assisted verification reduce the manual transcription and "
                        "review steps most likely to introduce errors, while strengthening traceability.",
        "why_it_matters": "This recommendation maps directly to the Digital Transformation Assessment "
                           "findings from Module 8.",
    },
    {
        "key": "q5",
        "prompt": "5️⃣ What is the primary objective of an Excelra Data Integrity engagement like this "
                  "one?",
        "options": [
            "Identify someone to blame for past errors",
            "Satisfy a single regulatory inspection",
            "Determine what happened using objective evidence, then build trusted, AI-ready data foundations",
            "Complete documentation as quickly as possible"
        ],
        "answer": "Determine what happened using objective evidence, then build trusted, AI-ready data foundations",
        "hint": "Think about what every module in this course built toward.",
        "explanation": "Excelra's engagements are never about blame or box-checking. The goal is an "
                        "evidence-based understanding of the client's data ecosystem that leads to a "
                        "trusted, AI-ready foundation for future decisions.",
        "why_it_matters": "This reflects the core philosophy behind every deliverable collected during "
                           "this engagement.",
    },
]

for q in QUESTIONS:
    qkey = q["key"]
    ak = f"m12_{qkey}_attempts"
    ck = f"m12_{qkey}_correct"
    rk = f"m12_{qkey}_reveal"

    st.markdown(f"**{q['prompt']}**")

    choice = st.radio(
        "Select one:",
        q["options"],
        index=None,
        key=f"m12_{qkey}_choice",
        label_visibility="collapsed",
        disabled=st.session_state[ck],
    )

    btn_label = "Check Answer" if st.session_state[ak] == 0 else "Check Answer (Final Attempt)"

    if not st.session_state[ck]:
        if st.button(btn_label, key=f"m12_{qkey}_submit"):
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

# Score display
score = sum(int(st.session_state.get(f"m12_{q['key']}_correct", False)) for q in QUESTIONS)
all_resolved = all(
    st.session_state.get(f"m12_{q['key']}_correct") or st.session_state.get(f"m12_{q['key']}_reveal")
    for q in QUESTIONS
)

if all_resolved:
    st.metric("🏆 Final Assessment Score", f"{score}/5")

# ---------------------------------------------------
# Unlock button — only shown when not already completed.
# XP lives ONLY here.
# ---------------------------------------------------

if all_resolved and not already_completed:
    if st.button("🔓 Present Final Assessment to Client", use_container_width=True):

        st.toast("📂 Final Data Integrity Assessment Report added to your case file.")
        st.toast("⭐ +100 XP Earned")
        st.toast("🏆 Badge Unlocked: Excelra Master Investigator")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(12)
        st.session_state.xp += 100

        if "Final Data Integrity Assessment Report" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Final Data Integrity Assessment Report")

        if "Excelra Master Investigator" not in st.session_state.badges:
            st.session_state.badges.append("Excelra Master Investigator")

        if all(m in st.session_state.completed_modules for m in range(1, 13)):
            st.session_state.certificate_unlocked = True
            st.toast("📜 Certificate Unlocked")

        if "user_id" in st.session_state:
            save_progress(st.session_state["user_id"])

        st.session_state.module12_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("📜 Generate Certificate", use_container_width=True, type="primary"):
            st.switch_page("pages/14_Certificate.py")
    with c2:
        if st.button("📝 Final Assessment", use_container_width=True):
            st.switch_page("pages/13_Final_Assessment.py")
    with c3:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")

elif not all_resolved:
    st.info("Resolve all five questions above to present your final assessment.")