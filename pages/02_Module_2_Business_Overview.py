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
    page_title="Module 2 – Business Overview",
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

for _q in ["m2_q1", "m2_q2", "m2_q3", "m2_q4"]:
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

already_completed = 2 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl2-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl2-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl2-status{ color:green; font-weight:bold; }
.exl2-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl2-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl2-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl2-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl2-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl2-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.5deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl2-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl2-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl2-ev-badge{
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
<div class="exl2-hero">
<h2>🏢 Mission 2: Understanding the Client's Business</h2>
<span class="exl2-status">● Engagement Active — Business Understanding</span>
<hr>
<p style="color:#5a1336;">
The first piece of evidence is confirmed. Before reviewing any laboratory or scientific
records, every Excelra engagement begins the same way: understanding the client's business.
</p>
<p style="color:#5a1336;">
Who they are, what data they generate, and why that data matters — this is the foundation
every Data Integrity assessment is built on.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(2 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
✅ Engagement Kickoff Complete

✅ Client Briefing Complete

🟢 Business Understanding In Progress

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
    <div class="exl2-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl2-glass">
    Good progress. The first evidence confirms there's a real discrepancy in the client's data.
    <br><br>
    But before we trace it, we need to understand who we're working with. Every department —
    Research & Development, Manufacturing, Quality Assurance, Regulatory Affairs — depends on
    the same underlying data being trustworthy.
    <br><br>
    A single bad value can ripple across the entire pharmaceutical lifecycle. Once you understand
    how this client's business runs on data, we'll be ready to trace exactly where things went wrong.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Client Scenario
# ---------------------------------------------------

st.subheader("🗒️ Client Scenario")

st.markdown("""
<div class="exl2-glass">
<b style="color:#b0005b;">Why has Excelra started with business understanding?</b>
<p style="font-size:0.88rem;color:#5a1336;margin-top:8px;">
Because a Data Integrity assessment without business context is just guesswork. Knowing what
the client does, what data they rely on, and how that data flows into AI and research decisions
is what lets Excelra later trace a discrepancy back to its real root cause — instead of treating
every issue the same way.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Business Flow
# ---------------------------------------------------

st.markdown("#### 🔄 Why Business Understanding Comes First")

st.markdown("""
<div class="exl2-flow">
    <div class="exl2-flow-step">Client Business</div>
    <div class="exl2-flow-arrow">➜</div>
    <div class="exl2-flow-step">Scientific Data Generation</div>
    <div class="exl2-flow-arrow">➜</div>
    <div class="exl2-flow-step">Data Collection</div>
    <div class="exl2-flow-arrow">➜</div>
    <div class="exl2-flow-step">Data Management</div>
    <div class="exl2-flow-arrow">➜</div>
    <div class="exl2-flow-step">AI & Analytics</div>
    <div class="exl2-flow-arrow">➜</div>
    <div class="exl2-flow-step">Research Decisions</div>
    <div class="exl2-flow-arrow">➜</div>
    <div class="exl2-flow-step">Patient Impact</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Today's Mission")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🏢", "Client Context", "Understand what Excelra's pharmaceutical clients actually do."),
    ("🧬", "Data Value", "See why scientific and life sciences data is so valuable."),
    ("🤖", "AI Dependence", "Understand how trusted data supports AI and research."),
    ("🔍", "Investigation First", "Learn why business understanding comes before technical investigation."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl2-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Module_2__Business_Overview.mp4")

# ---------------------------------------------------
# Concept Card — What is Scientific Data?
# ---------------------------------------------------

st.subheader("🔁 Explore Key Concepts")

with st.expander("🤔  What is Scientific Data?"):
    st.markdown("""
**Definition:** Scientific data is any information generated through research, experimentation,
or clinical work — laboratory results, molecular structures, protein data, clinical trial
records, scientific literature, and real-world patient data.

**Business Importance:** This data is the raw material behind every drug discovery program,
clinical decision, and AI model the client builds. If it isn't trustworthy, nothing built on
top of it can be trusted either.

**Real-World Example:** A molecular intelligence platform trained on inconsistent compound
data may recommend candidates that don't actually behave as predicted in the lab.
""")

# ---------------------------------------------------
# Types of pharmaceutical data
# ---------------------------------------------------

st.subheader("🧬 Types of Scientific & Pharmaceutical Data")

dt1, dt2, dt3, dt4 = st.columns(4)
data_types = [
    ("🧫", "Clinical Data", "Trial results, patient outcomes, and treatment records."),
    ("⚛️", "Molecular Data", "Compound structures and properties used in drug discovery."),
    ("🧬", "Protein Data", "Structural and functional data behind biologic therapies."),
    ("📚", "Literature & RWD", "Scientific publications and real-world evidence."),
]
for col, (icon, title, desc) in zip([dt1, dt2, dt3, dt4], data_types):
    col.markdown(f"""
    <div class="exl2-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl2-notebook">📌 Protecting Patient Safety</div>
<div class="exl2-notebook">📌 Maintaining Product Quality</div>
<div class="exl2-notebook">📌 Ensuring Regulatory Compliance</div>
<div class="exl2-notebook">📌 Building Customer & Partner Trust</div>
<div class="exl2-notebook">📌 Supporting Scientific & AI-Driven Decisions</div>
<div class="exl2-notebook">📌 Preventing Costly Financial Losses</div>
""", unsafe_allow_html=True)

st.success("""
👩‍💼 **Maya:** You've now seen how different parts of this pharmaceutical client's business
depend on the same underlying scientific data. If one value is recorded incorrectly, Research
& Development, Manufacturing, Quality Assurance, and Regulatory Affairs could all be affected.
Keep these connections in mind as you move into the investigation.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module2_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module2_show_completion", False):

    st.balloons()

    st.success("🎉 Business Understanding Document Verified!")

    st.markdown("""
    <div class="exl2-deliverable">
        <span class="exl2-ev-badge">📂 EVIDENCE ID: E-002</span>
        <h4>🗂 Business Understanding Document</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        <b>Key Finding:</b><br>
        Accurate scientific and laboratory data supports critical decisions across Research &
        Development, Manufacturing, Quality Assurance, and Regulatory Affairs.
        <br><br>
        <b>Why It Matters:</b><br>
        You have now documented the client's business domain, identified the major scientific
        data sources, and established the business context required before the Data Integrity
        investigation can begin.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 2 Completed

📂 Evidence Added: Business Understanding Document

Investigation Progress: 2 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Follow the laboratory workflow to identify where the discrepancy could have originated.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 3", use_container_width=True, type="primary"):
            st.session_state.module2_show_completion = False
            st.switch_page("pages/03_Module_3_End_to_End_Process.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module2_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module2_show_completion = False
            st.rerun()

    st.stop()

# ---------------------------------------------------
# 🔐 EVIDENCE VERIFICATION
# 4 questions — 2-attempt hint → reveal.
# XP is ONLY awarded inside the unlock button block below,
# and only when already_completed is False.
# ---------------------------------------------------

st.subheader("🔐 Evidence Verification")

st.caption(
    "👩‍💼 Maya: Before I add the Business Understanding Document to your case file, apply what you've learned."
)

questions = [
    {
        "key": "m2_q1",
        "prompt": "1️⃣ Why is Data Integrity considered a business-critical requirement in pharmaceutical organizations?",
        "options": [
            "It reduces employee workload.",
            "It ensures decisions are based on accurate and trustworthy data.",
            "It replaces Quality Assurance processes.",
            "It eliminates the need for regulatory inspections.",
        ],
        "answer": "It ensures decisions are based on accurate and trustworthy data.",
        "hint": "Think about what every downstream business decision ultimately depends on.",
        "explanation": "Data Integrity ensures decisions across the organization are based on accurate and trustworthy data — it doesn't replace QA or regulatory processes, it underpins them.",
        "why_it_matters": "This is why Excelra treats Data Integrity as foundational to every engagement, not a compliance checkbox.",
    },
    {
        "key": "m2_q2",
        "prompt": "2️⃣ Which business objective is most directly supported by maintaining accurate laboratory records?",
        "options": [
            "Increasing marketing campaigns",
            "Protecting patient safety and product quality",
            "Reducing laboratory equipment",
            "Improving office administration",
        ],
        "answer": "Protecting patient safety and product quality",
        "hint": "Consider who is ultimately affected if a laboratory record is wrong.",
        "explanation": "Accurate laboratory records directly protect patient safety and product quality — the core responsibilities of a pharmaceutical organization.",
        "why_it_matters": "Every business objective Excelra evaluates ultimately traces back to protecting patients and product quality.",
    },
    {
        "key": "m2_q3",
        "prompt": "3️⃣ What happens if scientific data used by AI is inconsistent or untrustworthy?",
        "options": [
            "The AI automatically corrects it",
            "AI outputs become unreliable and decisions made from them are at risk",
            "It only affects marketing reports",
            "It has no impact on AI results",
        ],
        "answer": "AI outputs become unreliable and decisions made from them are at risk",
        "hint": "Think back to why the client contacted Excelra in the first place.",
        "explanation": "Inconsistent or untrustworthy input data makes AI outputs unreliable, putting every decision built on those outputs at risk.",
        "why_it_matters": "This is the exact mechanism behind the client's original AI inconsistency issue.",
    },
    {
        "key": "m2_q4",
        "prompt": "4️⃣ Why does Excelra start an engagement by understanding the client's business before investigating data?",
        "options": [
            "To speed up billing",
            "Because business context shows where and why a data issue actually matters",
            "Business understanding is not required",
            "To skip the technical investigation entirely",
        ],
        "answer": "Because business context shows where and why a data issue actually matters",
        "hint": "Consider what would happen if Excelra investigated data without knowing the client's business.",
        "explanation": "Business context shows where and why a data issue actually matters, allowing Excelra to trace discrepancies to their real root cause instead of treating every issue the same way.",
        "why_it_matters": "This is the reasoning behind Excelra's engagement methodology, starting with business understanding before any technical investigation.",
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
    if st.button("🔓 Unlock Business Understanding Document", use_container_width=True):

        st.toast("📂 Business Understanding Document added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(2)
        st.session_state.current_module = 3
        st.session_state.xp += 25

        if "Business Understanding Document" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Business Understanding Document")

        save_progress(st.session_state["user_id"])

        st.session_state.module2_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 3", use_container_width=True, type="primary"):
            st.switch_page("pages/03_Module_3_End_to_End_Process.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")