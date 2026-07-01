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
    page_title="Module 3 – End-to-End Process & Data Journey",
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

for _q in ["module3_q1", "module3_q2"]:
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

already_completed = 3 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl3-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl3-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl3-status{ color:green; font-weight:bold; }
.exl3-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl3-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl3-flow{
    display:flex;
    align-items:center;
    flex-wrap:wrap;
    gap:6px;
    margin:18px 0;
}
.exl3-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl3-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl3-process-card{
    background:rgba(255,255,255,0.6);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:16px;
    margin-bottom:12px;
}
.exl3-process-card .exl3-step-num{
    display:inline-block;
    background:#b0005b;
    color:#fff;
    width:26px;
    height:26px;
    border-radius:50%;
    text-align:center;
    line-height:26px;
    font-size:0.8rem;
    font-weight:700;
    margin-right:8px;
}
.exl3-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.5deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl3-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl3-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl3-ev-badge{
    display:inline-block;
    background:#e8639f;
    color:#fff;
    font-size:0.75rem;
    font-weight:700;
    padding:3px 10px;
    border-radius:999px;
    margin-bottom:10px;
}
.exl3-trace-row{
    display:flex;
    align-items:center;
    gap:10px;
    background:rgba(255,255,255,0.7);
    border:1px solid #f3b8d4;
    border-radius:12px;
    padding:10px 14px;
    margin-bottom:8px;
    font-size:0.88rem;
    color:#5a1336;
}
.exl3-trace-flag{
    color:#b0005b;
    font-weight:700;
    background:#ffe1ee;
    padding:2px 8px;
    border-radius:8px;
    font-size:0.75rem;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Hero
# ---------------------------------------------------

st.markdown("""
<div class="exl3-hero">
<h2>🔄 Mission 3: Mapping the Client's Data Journey</h2>
<span class="exl3-status">● Engagement Active — Process Discovery</span>
<hr>
<p style="color:#5a1336;">
The business context is established. Now Excelra moves into <b>Process Discovery</b> —
reconstructing exactly how the client's data moves from creation to decision, before anyone
touches the AI model itself.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(3 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
✅ Engagement Kickoff Complete

✅ Business Understanding Complete

🟢 Process Discovery In Progress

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
    <div class="exl3-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl3-glass">
    The client reports that identical AI workflows are producing different results on the
    same inputs. It's tempting to dive straight into the model — but that's not how we work.
    <br><br>
    <i>"Whenever results become inconsistent, we first map the complete data journey.
    We cannot trust conclusions until we understand how the data moved through the
    organisation."</i>
    <br><br>
    Today, you're shadowing me while we reconstruct that journey end-to-end: where the
    data originates, which systems touch it, who transforms it, and where it's finally consumed.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Client Scenario
# ---------------------------------------------------

st.subheader("🗒️ Client Scenario")

st.markdown("""
<div class="exl3-glass">
<b style="color:#b0005b;">The Client's End-to-End Data Journey</b>
<p style="font-size:0.88rem;color:#5a1336;margin-top:8px;">
Identical AI workflows are producing different results on the same inputs. Before touching
the model, Excelra reconstructs the complete data journey — where it originates, which
systems touch it, who transforms it, and where it's finally consumed.
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("#### 🧭 The Client's End-to-End Data Journey")

st.markdown("""
<div class="exl3-flow">
    <div class="exl3-flow-step">Research Data Generated</div>
    <div class="exl3-flow-arrow">➜</div>
    <div class="exl3-flow-step">Enterprise Data Collection</div>
    <div class="exl3-flow-arrow">➜</div>
    <div class="exl3-flow-step">Validation & Standardization</div>
    <div class="exl3-flow-arrow">➜</div>
    <div class="exl3-flow-step">Data Integration</div>
    <div class="exl3-flow-arrow">➜</div>
    <div class="exl3-flow-step">Analytics / AI Models</div>
    <div class="exl3-flow-arrow">➜</div>
    <div class="exl3-flow-step">Business Decisions</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Today's Mission")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🗺️", "Map the Journey", "Reconstruct how data moves end-to-end across client systems."),
    ("🔗", "Data Lineage", "Trace each transformation data passes through."),
    ("🎯", "Source-to-Target", "Connect where data starts to where it's finally used."),
    ("⚠️", "Risk Points", "Spot which steps are most likely to introduce errors."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl3-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Business_Overview mod 3.mp4")
st.caption("Replace this with your narrated walkthrough.")

# ---------------------------------------------------
# Process Cards — NOW IN DROPDOWN (expander) FORMAT
# ---------------------------------------------------

st.subheader("📂 Process Discovery: Stage by Stage")

process_stages = [
    {
        "num": 1,
        "title": "Research Data Generated",
        "what": "Instruments, lab notebooks, and scientific platforms produce raw research data.",
        "who": "Scientists and lab analysts at the client site.",
        "why": "If the source data is wrong, everything downstream inherits the error.",
    },
    {
        "num": 2,
        "title": "Enterprise Data Collection",
        "what": "Raw data is pulled into the client's central systems for storage.",
        "who": "Data engineering and LIMS/ELN administrators.",
        "why": "Collection gaps or mismatched formats can silently drop or corrupt records.",
    },
    {
        "num": 3,
        "title": "Validation & Standardization",
        "what": "Data is checked, cleaned, and normalized into a common structure.",
        "who": "Data quality and informatics teams.",
        "why": "Inconsistent standardization is one of the most common sources of irreproducible results.",
    },
    {
        "num": 4,
        "title": "Data Integration",
        "what": "Standardized data is merged across multiple sources and systems.",
        "who": "Data integration engineers.",
        "why": "Integration logic errors can quietly combine data incorrectly across systems.",
    },
    {
        "num": 5,
        "title": "Analytics / AI Models",
        "what": "Models consume the integrated data to generate predictions and insights.",
        "who": "Data scientists and AI/ML teams.",
        "why": "A model is only as trustworthy as the data journey that fed it.",
    },
    {
        "num": 6,
        "title": "Business Decisions",
        "what": "Outputs inform research, regulatory, and commercial decisions.",
        "who": "Scientific leadership and business stakeholders.",
        "why": "This is where a hidden data issue finally becomes a visible business risk.",
    },
]

for stage in process_stages:
    with st.expander(f"🔹 {stage['num']}. {stage['title']}"):
        st.markdown(f"""
        <p style="font-size:0.85rem;color:#5a1336;margin:8px 0 2px 0;"><b>What happens:</b> {stage['what']}</p>
        <p style="font-size:0.85rem;color:#5a1336;margin:2px 0;"><b>Who's responsible:</b> {stage['who']}</p>
        <p style="font-size:0.85rem;color:#5a1336;margin:2px 0;"><b>Why it matters:</b> {stage['why']}</p>
        """, unsafe_allow_html=True)

# ---------------------------------------------------
# Concept Cards — Data Lineage / Traceability
# ---------------------------------------------------

st.subheader("🔁 Explore Key Concepts")

fc1, fc2 = st.columns(2)

with fc1:
    with st.expander("🤔  What is Data Lineage?"):
        st.markdown("""
**Definition:** Data lineage is the documented record of where data came from, every
transformation it went through, and where it ends up.

**Business Importance:** Without lineage, a discrepancy can't be traced back to its origin —
investigators are left guessing instead of following evidence.

**Example:** Knowing that a value passed through "Validation & Standardization" before
reaching the AI model lets Excelra test that exact step for errors, instead of the whole pipeline.
""")

with fc2:
    with st.expander("🤔  What is Traceability?"):
        st.markdown("""
**Definition:** Traceability is the ability to follow a single data point through every
system and transformation it passed through, end to end.

**Business Relevance:** Regulators and clients both expect traceable data — it's what
allows an organization to prove a result is genuine, not just plausible.
""")

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl3-notebook">📌 Where could data quality be affected in this journey?</div>
<div class="exl3-notebook">📌 Which transformation step introduces the most risk?</div>
<div class="exl3-notebook">📌 How would Excelra verify this step is working correctly?</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Why This Matters
# ---------------------------------------------------

st.subheader("💼 Why This Matters")

b1, b2, b3, b4 = st.columns(4)
impact_cards = [
    ("🤖", "Better AI Predictions", "A traceable pipeline means models can be trusted, not just hoped to work."),
    ("⚡", "Faster Regulatory Reviews", "Clear lineage shortens audit and inspection cycles."),
    ("🔬", "Reliable Research", "Scientists can reproduce results with confidence."),
    ("🤝", "Trusted Decision Making", "Leadership acts on data they know is sound."),
]
for col, (icon, title, desc) in zip([b1, b2, b3, b4], impact_cards):
    col.markdown(f"""
    <div class="exl3-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

st.success("""
👩‍💼 **Maya:** Whenever results become inconsistent, we first map the complete data journey.
We cannot trust conclusions until we understand how the data moved through the organisation.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module3_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module3_show_completion", False):

    st.balloons()

    st.success("🎉 Process Map Verified!")

    st.markdown("""
    <div class="exl3-deliverable">
        <span class="exl3-ev-badge">📂 EVIDENCE ID: E-003</span>
        <h4>🔄 End-to-End Process Map</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        You have successfully reconstructed the client's enterprise data journey — from research
        data generation through validation, integration, analytics, and final business use.
        This process map becomes the foundation for identifying Data Integrity risks in the
        next phase of the engagement.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 🔍 Traced Data Journey")
    trace_rows = [
        ("Research Data Generated", "Confirmed source", False),
        ("Enterprise Data Collection", "Confirmed intact", False),
        ("Validation & Standardization", "⚠ Flagged for review", True),
        ("Data Integration", "Confirmed intact", False),
        ("Analytics / AI Models", "Inconsistent output observed here", True),
        ("Business Decisions", "Impacted by upstream issue", False),
    ]
    for step, note, flagged in trace_rows:
        flag_html = '<span class="exl3-trace-flag">RISK POINT</span>' if flagged else ""
        st.markdown(f"""
        <div class="exl3-trace-row">
            <b style="min-width:230px;">{step}</b> — {note} {flag_html}
        </div>
        """, unsafe_allow_html=True)

    st.success("""
✔ Mission 3 Completed

📂 Evidence Added: End-to-End Process Map

Investigation Progress: 3 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Verify data lineage at the flagged steps to confirm where integrity controls should be applied.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 4", use_container_width=True, type="primary"):
            st.session_state.module3_show_completion = False
            st.switch_page("pages/04_Module_4_Key_Terminologies.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module3_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module3_show_completion = False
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
    "👩‍💼 Maya: Before I add the Process Map to your case file, I need to verify you understand the data journey."
)

questions = [
    {
        "key": "module3_q1",
        "prompt": "1️⃣ Which stage in the journey produces the data that everything downstream depends on?",
        "options": [
            "Business Decisions",
            "Research Data Generated",
            "Analytics / AI Models",
            "Data Integration",
        ],
        "answer": "Research Data Generated",
        "hint": "Think about which stage comes first in the pipeline — everything else builds on it.",
        "explanation": "All downstream stages — collection, validation, integration, and analytics — depend on the quality of the original research data.",
        "why_it_matters": "Excelra always starts process discovery at the source, because errors introduced here propagate through every later stage.",
    },
    {
        "key": "module3_q2",
        "prompt": "2️⃣ Why does Excelra map the full data journey before investigating the AI model itself?",
        "options": [
            "To increase project billing",
            "Because the model can't be trusted until the data that feeds it is understood",
            "To avoid talking to the data science team",
            "Because AI models never contain errors",
        ],
        "answer": "Because the model can't be trusted until the data that feeds it is understood",
        "hint": "Remember Maya's quote about why Excelra never jumps straight to the model.",
        "explanation": "An AI model can only be evaluated fairly once you know the data that produced its inputs is reliable and traceable.",
        "why_it_matters": "This is exactly why this client's inconsistent AI results trace back to a data journey issue, not a software bug.",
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
    if st.button("🔓 Unlock End-to-End Process Map", use_container_width=True):

        st.toast("📂 End-to-End Process Map added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(3)
        st.session_state.current_module = 4
        st.session_state.xp += 25

        if "End-to-End Process Map" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("End-to-End Process Map")

        save_progress(st.session_state["user_id"])

        st.session_state.module3_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 4", use_container_width=True, type="primary"):
            st.switch_page("pages/04_Module_4_Key_Terminologies.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")