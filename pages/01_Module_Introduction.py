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
    page_title="Module 1 – Introduction",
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

for _q in ["m1_q1", "m1_q2"]:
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

already_completed = 1 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl1-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl1-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl1-hero .exl1-quote{
    font-style:italic;
    color:#9c1b5c;
    border-left:3px solid #e8639f;
    padding-left:14px;
    margin:14px 0;
}
.exl1-status{ color:green; font-weight:bold; }
.exl1-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl1-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl1-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl1-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl1-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl1-concept-card{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:18px;
    margin-bottom:14px;
}
.exl1-concept-card .exl1-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl1-concept-card p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl1-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.5deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl1-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl1-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl1-ev-badge{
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
<div class="exl1-hero">
<h2>🧬 Mission 1: Welcome to Excelra</h2>
<span class="exl1-status">● Engagement Kickoff — Data Integrity & Digital Transformation</span>
<div class="exl1-quote">"Every reliable AI model begins with trustworthy data."</div>
<hr>
<p style="color:#5a1336;">
Today is your first client engagement. A global pharmaceutical organization has requested
Excelra's support after observing inconsistencies in its AI-driven research workflows.
</p>
<p style="color:#5a1336;font-weight:600;">
Can you discover where trust in the data has been compromised?
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(1 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
🟢 Engagement Kickoff In Progress

⬜ Business Understanding

⬜ Process Discovery

⬜ Terminology Foundation

⬜ Stakeholder Discovery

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
    <div class="exl1-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl1-glass">
    Welcome to the team. I'm Maya, and I lead Data Integrity engagements here at Excelra.
    <br><br>
    We've just been engaged by a global pharmaceutical client building AI-powered solutions for
    drug discovery, molecular intelligence, clinical trial analytics, and scientific data platforms.
    <br><br>
    Their models used to behave consistently. Lately, the same analyses are producing different
    results — and nobody can explain why. No bug. No security breach.
    <br><br>
    You'll be joining this engagement as a Graduate Trainee on my team. Let's get you up to speed.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Client Scenario
# ---------------------------------------------------

st.subheader("🗒️ Client Scenario")

st.markdown("""
<div class="exl1-glass">
<b style="color:#b0005b;">Why has the client contacted Excelra?</b>
<p style="font-size:0.88rem;color:#5a1336;margin-top:8px;">
A global pharmaceutical organization has requested Excelra's support after observing
inconsistencies in its AI-driven research workflows. AI outputs became inconsistent across
repeated runs, scientists cannot reproduce previous analyses, confidence in enterprise data
has decreased, and business decisions are now at risk.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Engagement Process Flow
# ---------------------------------------------------

st.markdown("#### 🔄 Engagement Process")

st.markdown("""
<div class="exl1-flow">
    <div class="exl1-flow-step">Client Concern</div>
    <div class="exl1-flow-arrow">➜</div>
    <div class="exl1-flow-step">Excelra Assessment</div>
    <div class="exl1-flow-arrow">➜</div>
    <div class="exl1-flow-step">Data Investigation</div>
    <div class="exl1-flow-arrow">➜</div>
    <div class="exl1-flow-step">Root Cause Identification</div>
    <div class="exl1-flow-arrow">➜</div>
    <div class="exl1-flow-step">Recommendations</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Business Impact (Mission Objectives)
# ---------------------------------------------------

st.subheader("🎯 Business Impact")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🤖", "AI Reliability", "Inconsistent data quietly erodes model accuracy and reproducibility."),
    ("⏱️", "Research Efficiency", "Scientists lose time re-validating results that should already be trustworthy."),
    ("📋", "Regulatory Readiness", "Poor traceability creates risk during audits and regulatory submissions."),
    ("🤝", "Business Confidence", "Leadership can't make sound decisions on data they can't trust."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl1-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Data_Integrity_Overview.mp4")

# ---------------------------------------------------
# Concept Card
# ---------------------------------------------------

st.subheader("🔁 Explore Key Concepts")


def concept_card(icon, name, definition, business_example, why_it_matters):
    with st.expander(f"{icon}  {name}"):
        st.markdown(f"""
        <div class="exl1-concept-card" style="margin-bottom:0;">
            <div class="exl1-label">Definition</div>
            <p>{definition}</p>
            <div class="exl1-label">Business Example</div>
            <p>{business_example}</p>
            <div class="exl1-label">Why Excelra Cares</div>
            <p>{why_it_matters}</p>
        </div>
        """, unsafe_allow_html=True)


concept_card(
    "🤔", "What is Data Integrity?",
    "Data Integrity means data remains accurate, complete, consistent, and trustworthy "
    "throughout its entire lifecycle — from the moment it is generated to the moment it "
    "informs a decision.",
    "A clinical analytics model trained on inconsistently recorded lab values may silently "
    "produce different conclusions each time it runs — exactly the kind of issue this client "
    "is now facing.",
    "AI and analytics systems are only as reliable as the data feeding them. Without integrity, "
    "even the most advanced model produces results no one can trust.",
)

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl1-notebook">📌 AI outputs became inconsistent across repeated runs</div>
<div class="exl1-notebook">📌 Scientists cannot reproduce previous analyses</div>
<div class="exl1-notebook">📌 Confidence in enterprise data has decreased</div>
<div class="exl1-notebook">📌 Business decisions are now at risk</div>
""", unsafe_allow_html=True)

st.success("""
👩‍💼 **Maya:** Many organizations invest in Artificial Intelligence before fully understanding
their business processes or the quality of their underlying data. Excelra's methodology reduces
this risk by ensuring every recommendation is built upon trusted, governed, and well-understood
enterprise data.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module1_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module1_show_completion", False):

    st.balloons()

    st.success("🎉 Client Engagement Brief Verified!")

    st.markdown("""
    <div class="exl1-deliverable">
        <span class="exl1-ev-badge">📂 EVIDENCE ID: E-001</span>
        <h4>📋 Client Engagement Brief</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        Excelra has been engaged by a Life Sciences client experiencing inconsistent scientific
        data across multiple enterprise systems. Before recommending AI, automation, or technology
        solutions, our consulting team must first understand the client's business processes,
        stakeholders, and data ecosystem.
        <br><br>
        <b>Key Finding:</b><br>
        Business understanding must always precede technical implementation. Trusted enterprise
        data is the foundation of reliable analytics and AI, and technology cannot solve poorly
        understood business problems. Data Integrity begins with understanding how data is
        created, used, and governed.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 1 Completed

📂 Evidence Added: Client Engagement Brief

Investigation Progress: 1 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Document the client's business domain and identify major scientific data sources.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 2", use_container_width=True, type="primary"):
            st.session_state.module1_show_completion = False
            st.switch_page("pages/02_Module_2_Business_Overview.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module1_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module1_show_completion = False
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
    "👩‍💼 Maya: Before I add the Client Engagement Brief to your case file, apply what you've learned."
)

questions = [
    {
        "key": "m1_q1",
        "prompt": "1️⃣ What does Data Integrity primarily ensure?",
        "options": [
            "Faster software performance",
            "Data remains accurate, complete and trustworthy throughout its lifecycle",
            "Lower storage costs",
            "Fewer employees needed for data entry",
        ],
        "answer": "Data remains accurate, complete and trustworthy throughout its lifecycle",
        "hint": "Think about what AI models need in order to produce consistent, reliable results.",
        "explanation": "Data Integrity is about preserving accuracy, completeness, and trustworthiness across the entire data lifecycle — not about speed or cost.",
        "why_it_matters": "On real engagements, Excelra assesses this lifecycle to find exactly where trust breaks down before recommending fixes.",
    },
    {
        "key": "m1_q2",
        "prompt": "2️⃣ Why does AI depend so heavily on data quality?",
        "options": [
            "AI can correct bad data automatically",
            "AI models inherit and amplify whatever issues exist in their input data",
            "AI does not use historical data",
            "Data quality only matters for manual reporting",
        ],
        "answer": "AI models inherit and amplify whatever issues exist in their input data",
        "hint": "Consider why the client's AI outputs became inconsistent even though no bug was found.",
        "explanation": "AI systems learn patterns directly from their input data, so inconsistencies or errors in that data are reflected — and often amplified — in the outputs.",
        "why_it_matters": "This is precisely why the client's models are misbehaving: the issue isn't the software, it's the data feeding it.",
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
    if st.button("🔓 Unlock Client Engagement Brief", use_container_width=True):

        st.toast("📂 Client Engagement Brief added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(1)
        st.session_state.current_module = 2
        st.session_state.xp += 25

        if "Client Engagement Brief" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Client Engagement Brief")

        save_progress(st.session_state["user_id"])

        st.session_state.module1_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 2", use_container_width=True, type="primary"):
            st.switch_page("pages/02_Module_2_Business_Overview.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")