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
    page_title="Module 10 – AI Readiness Assessment",
    page_icon="🤖",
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

for _q in ["m10_q1", "m10_q2"]:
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

already_completed = 10 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl10-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl10-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl10-status{ color:green; font-weight:bold; }
.exl10-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl10-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl10-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl10-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl10-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl10-concept-card{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:18px;
    margin-bottom:14px;
}
.exl10-concept-card .exl10-concept-name{
    color:#b0005b;
    font-weight:700;
    font-size:1.0rem;
    margin-bottom:6px;
}
.exl10-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl10-concept-card p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl10-score-card{
    background:rgba(255,255,255,0.6);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:16px;
    text-align:center;
    box-shadow:0 3px 10px rgba(176,0,91,0.07);
}
.exl10-score-value{
    font-size:28px;
    font-weight:800;
    color:#b0005b;
}
.exl10-score-label{
    font-weight:600;
    color:#6b0040;
    margin-top:4px;
}
.exl10-score-bar-bg{
    background:#ffe0ec;
    border-radius:8px;
    height:8px;
    margin-top:10px;
    overflow:hidden;
}
.exl10-score-bar-fill{
    height:8px;
    border-radius:8px;
    background:linear-gradient(90deg,#ff6fa5,#b0005b);
}
.exl10-impact-chain{
    display:flex;
    flex-direction:column;
    align-items:center;
    gap:4px;
    padding:10px 0;
}
.exl10-impact-step{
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
.exl10-impact-arrow{ color:#e8639f; font-size:16px; }
.exl10-risk{
    background:linear-gradient(135deg,#fff5f9,#fff);
    border-left:4px solid #e8639f;
    border-radius:10px;
    padding:12px 16px;
    margin-bottom:10px;
    font-size:0.87rem;
    color:#5a1336;
}
.exl10-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.5deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl10-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl10-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl10-ev-badge{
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
<div class="exl10-hero">
<h2>🤖 Mission 10: AI Readiness Assessment</h2>
<span class="exl10-status">● Investigation Active — AI Readiness Review</span>
<hr>
<p style="color:#5a1336;">
The client believes Artificial Intelligence is the solution to their business challenges.
Before recommending AI, Excelra first evaluates whether the organization's data ecosystem
is actually AI-ready. AI is not the starting point — trusted data is.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(10 / 12)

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

🟢 AI Readiness Assessment In Progress

⬜ Final Investigation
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
    if i < 7:
        cols[i].success(stage)
    else:
        cols[i].info(stage)

# ---------------------------------------------------
# Maya Briefing
# ---------------------------------------------------

col_a, col_b = st.columns([1, 2])

with col_a:
    st.markdown("""
    <div class="exl10-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍🔬</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Chief Data Integrity Officer<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl10-glass">
    We've now assessed the client's business, processes, systems, compliance, technology,
    and data quality.
    <br><br>
    The client believes Artificial Intelligence is the solution to their business challenges.
    However, before recommending AI, Excelra first evaluates whether the organization's data
    ecosystem is actually AI-ready.
    <br><br>
    <b>AI is not the starting point. Trusted data is.</b>
    <br><br>
    Today's mission is to determine whether the client has the right foundation to
    successfully adopt AI.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🧭", "Define Readiness", "Explain what AI Readiness means and why trusted data comes first."),
    ("🤖", "AI vs ML", "Distinguish between AI and Machine Learning within a consulting context."),
    ("🛡️", "Governance & Oversight", "Recognize the role of Data Curation, Governance, and Human Oversight."),
    ("⚠️", "Spot the Risks", "Identify the risks of deploying AI on ungoverned or low-quality data."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl10-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Investigation Briefing")
st.video("assets/videos/Future_of_Data_Integrity 10.mp4")
st.caption("""
👩‍🔬 **Maya's Briefing** — This briefing explores how Excelra assesses AI Readiness: the data,
governance, and human oversight foundations a client needs before AI can be trusted with real
decisions.
""")

# ---------------------------------------------------
# AI Readiness Value Chain
# ---------------------------------------------------

st.markdown("#### 🔗 The AI Readiness Value Chain")

st.markdown("""
<div class="exl10-flow">
    <div class="exl10-flow-step">Business Problem</div>
    <div class="exl10-flow-arrow">➜</div>
    <div class="exl10-flow-step">Trusted Data</div>
    <div class="exl10-flow-arrow">➜</div>
    <div class="exl10-flow-step">Data Quality Validation</div>
    <div class="exl10-flow-arrow">➜</div>
    <div class="exl10-flow-step">Data Engineering</div>
    <div class="exl10-flow-arrow">➜</div>
    <div class="exl10-flow-step">AI-Ready Dataset</div>
    <div class="exl10-flow-arrow">➜</div>
    <div class="exl10-flow-step">Machine Learning Model</div>
    <div class="exl10-flow-arrow">➜</div>
    <div class="exl10-flow-step">Model Validation</div>
    <div class="exl10-flow-arrow">➜</div>
    <div class="exl10-flow-step">Business Decisions</div>
</div>
""", unsafe_allow_html=True)

with st.expander("📖 What happens at each stage — and where Excelra adds value"):
    st.markdown("""
- **Business Problem** — What decision is the client actually trying to improve? AI without a clear
  business question risks solving the wrong thing.
- **Trusted Data** — Data must already have passed Data Quality Assessment. *Integrity risk:* deploying
  AI on unverified data silently propagates errors.
- **Data Quality Validation** — Excelra re-confirms accuracy, completeness, and consistency specifically
  for the AI use case.
- **Data Engineering** — Pipelines connect, transform, and prepare data at scale. *Integrity risk:*
  undocumented transformations break auditability.
- **AI-Ready Dataset** — Curated, governed, and traceable — every record can be linked back to its source.
- **Machine Learning Model** — The model learns patterns from the AI-ready dataset, no earlier.
- **Model Validation** — Outputs are tested against known outcomes before anyone relies on them.
  *Integrity risk:* unvalidated models create false confidence.
- **Business Decisions** — Only validated, explainable outputs reach decision-makers and regulators.
""")

# ---------------------------------------------------
# AI Readiness Dashboard
# ---------------------------------------------------

st.subheader("📊 AI Readiness Dashboard — Client Snapshot")

dimensions = [
    ("Data Trust", 74),
    ("Governance", 52),
    ("Data Engineering", 65),
    ("Explainability", 48),
    ("Human Oversight", 90),
    ("Auditability", 55),
]

score_cols = st.columns(6)
for col, (name, score) in zip(score_cols, dimensions):
    col.markdown(f"""
    <div class="exl10-score-card">
        <div class="exl10-score-value">{score}%</div>
        <div class="exl10-score-label">{name}</div>
        <div class="exl10-score-bar-bg">
            <div class="exl10-score-bar-fill" style="width:{score}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.caption("Excelra's AI Readiness profile — low Governance and Explainability scores mean this client "
           "is not yet ready for full AI deployment.")

# ---------------------------------------------------
# AI Readiness Concepts (dropdown cards)
# ---------------------------------------------------

st.subheader("🃏 AI Readiness Concepts")


def concept_card(icon, name, definition, example, excelra_role):
    with st.expander(f"{icon}  {name}"):
        st.markdown(f"""
        <div class="exl10-concept-card" style="margin-bottom:0;">
            <div class="exl10-label">Definition</div>
            <p>{definition}</p>
            <div class="exl10-label">Example</div>
            <p>{example}</p>
            <div class="exl10-label">Excelra Role</div>
            <p>{excelra_role}</p>
        </div>
        """, unsafe_allow_html=True)


concept_card(
    "🛡️", "Responsible AI",
    "Designing and operating AI systems ethically, safely, and transparently.",
    "An AI model flags its confidence level instead of presenting predictions as certain.",
    "Excelra checks that clients can explain and defend every AI-driven decision.",
)

concept_card(
    "🧹", "Data Curation",
    "Selecting, organizing, and maintaining data so it stays trustworthy over time.",
    "Deprecated compound records are archived instead of silently reused in training.",
    "Excelra curates datasets so AI always learns from current, verified information.",
)

concept_card(
    "📋", "AI Governance",
    "The policies and accountability structures that control how AI is built and used.",
    "A defined owner must approve any model before it influences a business decision.",
    "Without governance, no one is accountable when an AI recommendation goes wrong.",
)

concept_card(
    "🔍", "Explainable AI",
    "The ability to understand and justify why a model produced a given output.",
    "A model shows which data features drove a drug-candidate ranking.",
    "Regulators and scientists must be able to trace an AI decision back to its evidence.",
)

# ---------------------------------------------------
# Business Impact Chain
# ---------------------------------------------------

st.subheader("💡 From Trusted Data to Business Impact")

impact_steps = [
    "Trusted Data", "Reliable AI", "Faster Research",
    "Regulatory Confidence", "Better Decisions", "Improved Patient Outcomes"
]

impact_html = '<div class="exl10-impact-chain">'
for i, step in enumerate(impact_steps):
    impact_html += f'<div class="exl10-impact-step">{step}</div>'
    if i < len(impact_steps) - 1:
        impact_html += '<div class="exl10-impact-arrow">⬇</div>'
impact_html += '</div>'

st.markdown(f'<div class="exl10-glass">{impact_html}</div>', unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Consulting Scenario
# ---------------------------------------------------

st.subheader("🧪 Investigation Scenario: The Drug Candidate Prioritization Case")

with st.expander("📂 Open Case File"):
    st.markdown("""
The client wants to deploy an AI model to prioritize promising drug candidates. However, Excelra
discovers **missing metadata**, **duplicate scientific records**, **inconsistent terminology**, and
**poor auditability** across the underlying datasets.

> 👩‍🔬 **Maya:** "Improving the AI model will not solve the problem. The underlying data must first
> become trustworthy."
""")

    before_col, after_col = st.columns(2)
    with before_col:
        st.markdown("""
<div class="exl10-glass">
<b style="color:#b0005b;">🔴 Before AI Readiness Assessment</b><br><br>
<p style="font-size:0.87rem;color:#5a1336;">
• No defined data owner or governance policy<br>
• Duplicate and inconsistent compound records<br>
• Model outputs cannot be traced back to source data
</p>
</div>
""", unsafe_allow_html=True)
    with after_col:
        st.markdown("""
<div class="exl10-glass">
<b style="color:#b0005b;">🟢 After AI Readiness Assessment</b><br><br>
<p style="font-size:0.87rem;color:#5a1336;">
• Governance roles and approval workflow defined<br>
• Records curated, deduplicated, and standardized<br>
• Every prediction is explainable and auditable
</p>
</div>
""", unsafe_allow_html=True)

    st.caption("A more advanced model cannot compensate for an untrustworthy data foundation.")

# ---------------------------------------------------
# Where Readiness Can Be Lost
# ---------------------------------------------------

st.subheader("⚠️ Where AI Readiness Can Be Lost")

st.markdown("""
<div class="exl10-risk">❌ <b>Ungoverned data</b> — No defined owner means no one is accountable when a model goes wrong.</div>
<div class="exl10-risk">❌ <b>Missing metadata</b> — A dataset without lineage cannot be traced back to its source.</div>
<div class="exl10-risk">❌ <b>Unresolved duplicates</b> — Inconsistent records silently bias model training.</div>
<div class="exl10-risk">❌ <b>No explainability</b> — Outputs that cannot be justified cannot be trusted by regulators.</div>
<div class="exl10-risk">❌ <b>No human oversight</b> — Statistical performance alone does not establish accountability.</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Excelra's Assessment Perspective
# ---------------------------------------------------

st.subheader("🔍 How Excelra Evaluates AI Readiness")

st.markdown("""
| Assessment Area | Excelra Question |
|---|---|
| Data Trust | Has this data already passed Data Quality Assessment? |
| Governance | Is there a defined owner accountable for this dataset and model? |
| Data Engineering | Are pipelines documented, validated, and auditable? |
| Explainability | Can every prediction be traced back to its evidence? |
| Human Oversight | Is a qualified person accountable for every AI-driven decision? |
""")

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl10-notebook">📌 Is the client's data ready for AI?</div>
<div class="exl10-notebook">📌 Which risks must be addressed before deployment?</div>
<div class="exl10-notebook">📌 How does Excelra evaluate AI readiness?</div>
<div class="exl10-notebook">📌 Why is governance essential?</div>
""", unsafe_allow_html=True)

st.success("""
👩‍🔬 **Maya:** AI is not the starting point — trusted data is. Every dimension we've reviewed
today either strengthens or weakens the client's ability to deploy AI responsibly, depending on
how well it's governed.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module10_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module10_show_completion", False):

    st.balloons()

    st.success("🎉 AI Readiness Assessment Verified!")

    st.markdown("""
    <div class="exl10-deliverable">
        <span class="exl10-ev-badge">📂 EVIDENCE ID: E-010</span>
        <h4>🤖 AI Readiness Assessment Report</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        You have assessed whether the client's data ecosystem is truly ready for AI, and
        confirmed that trusted data, strong governance, and human oversight matter more than
        the algorithm itself.
        <br><br>
        <b>Key Finding:</b><br>
        The client's data ecosystem showed strong human oversight but weak governance,
        explainability, and auditability — meaning AI adoption should proceed only after these
        gaps are addressed. Deploying AI on an ungoverned foundation would have scaled the
        client's existing data issues rather than solving them.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 10 Completed

📂 Evidence Added: AI Readiness Assessment Report

Investigation Progress: 10 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Investigate how Quality Culture, CAPA, and Continuous Improvement help
organizations sustain Data Integrity and AI Readiness over time.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 11", use_container_width=True, type="primary"):
            st.session_state.module10_show_completion = False
            st.switch_page("pages/11_Module11.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module10_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module10_show_completion = False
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
        "key": "m10_q1",
        "prompt": "1️⃣ A client wants to deploy an AI model trained on incomplete and inconsistent "
                  "datasets. What should Excelra recommend before deployment?",
        "options": [
            "Deploy the model immediately and monitor for errors afterward",
            "Increase the AI model's computing power",
            "Assess and improve the underlying data quality and governance before deployment",
            "Replace the AI model with a simpler algorithm"
        ],
        "answer": "Assess and improve the underlying data quality and governance before deployment",
        "hint": "Think about what Excelra always evaluates before recommending AI adoption.",
        "explanation": "Excelra's methodology is data-first: AI is only as reliable as the data and "
                        "governance behind it. Deploying on ungoverned or low-quality data would simply "
                        "scale the existing errors, not fix them.",
        "why_it_matters": "This is the core recommendation Excelra will make in the AI Readiness "
                           "Assessment for this client.",
    },
    {
        "key": "m10_q2",
        "prompt": "2️⃣ Why does Excelra insist on Explainable AI and human oversight, even when a "
                  "model performs well statistically?",
        "options": [
            "Because regulators require slower processes",
            "Because qualified personnel remain accountable for scientific and regulatory decisions, "
            "and outputs must be traceable to their evidence",
            "Because AI models cannot process large datasets",
            "Because explainability improves model speed"
        ],
        "answer": "Because qualified personnel remain accountable for scientific and regulatory "
                  "decisions, and outputs must be traceable to their evidence",
        "hint": "Consider who is ultimately accountable when an AI-driven decision is questioned.",
        "explanation": "Statistical performance alone doesn't establish trust. Regulators and scientists "
                        "need to trace a recommendation back to its evidence, and accountability always "
                        "remains with qualified personnel — this is core to Excelra's Responsible AI stance.",
        "why_it_matters": "This is the accountability gap Excelra identified in this client's AI "
                           "platform — the reason human oversight cannot be removed even as models mature.",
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
    if st.button("🔓 Unlock AI Readiness Assessment Report", use_container_width=True):

        st.toast("📂 AI Readiness Assessment Report added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(10)
        st.session_state.current_module = 11
        st.session_state.xp += 25

        if "AI Readiness Assessment Report" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("AI Readiness Assessment Report")

        save_progress(st.session_state["user_id"])

        st.session_state.module10_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 11", use_container_width=True, type="primary"):
            st.switch_page("pages/11_Module_11_Summary.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")
elif not all_resolved:
    st.info("Resolve both questions above to unlock today's deliverable.")