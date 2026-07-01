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
    page_title="Module 6 – Enterprise Data Landscape",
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

for _q in ["m6_q1", "m6_q2"]:
    if f"{_q}_attempts" not in st.session_state:
        st.session_state[f"{_q}_attempts"] = 0
    if f"{_q}_correct" not in st.session_state:
        st.session_state[f"{_q}_correct"] = False
    if f"{_q}_reveal" not in st.session_state:
        st.session_state[f"{_q}_reveal"] = False

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl6-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl6-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl6-status{ color:green; font-weight:bold; }
.exl6-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl6-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl6-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl6-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl6-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl6-system-card{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:18px;
    margin-bottom:14px;
}
.exl6-system-card .exl6-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl6-system-card p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl6-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.7deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl6-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl6-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl6-badge-block{
    background:linear-gradient(135deg,#fff0f7,#ffe0ef);
    border:2px solid #b0005b;
    border-radius:18px;
    padding:24px;
    text-align:center;
    margin:16px 0;
}
.exl6-badge-icon{ font-size:3rem; }
.exl6-badge-name{ color:#b0005b; font-weight:700; font-size:1.2rem; margin-top:6px; }
.exl6-badge-desc{ color:#5a1336; font-size:0.88rem; margin-top:4px; }
.exl6-ev-badge{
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
# Completion guard — evaluated ONCE at top
# XP is NEVER awarded anywhere else in this file
# ---------------------------------------------------

already_completed = 6 in st.session_state.completed_modules

# ---------------------------------------------------
# Hero
# ---------------------------------------------------

st.markdown("""
<div class="exl6-hero">
<h2>🗺️ Mission 6: Mapping the Enterprise Data Landscape</h2>
<span class="exl6-status">● Engagement Active — Enterprise Systems Discovery</span>
<hr>
<p style="color:#5a1336;">
Every stakeholder has been identified. Now Excelra begins the next phase of the engagement:
discovering exactly where the client's data lives. Before we can find where integrity breaks
down, we must know every system involved.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are currently reviewing the content. No additional XP or badges will be awarded.")

st.progress(6 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
✅ Engagement Kickoff Complete

✅ Business Understanding Complete

✅ Process Discovery Complete

✅ Terminology Foundation Complete

✅ Stakeholder Discovery Complete

🟢 Enterprise Data Landscape Discovery In Progress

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
    <div class="exl6-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl6-glass">
    We've mapped the process and identified the people. Now we need to answer the question
    every Excelra engagement asks before anything else: <i>where does the client's data
    actually live?</i>
    <br><br>
    This client stores scientific information across multiple enterprise platforms — research
    systems, LIMS, ELN, clinical databases, integration layers, data lakes, and AI platforms.
    Each one touches the data at a different point.
    <br><br>
    The client believes their AI platform is failing. Excelra suspects the issue may have
    originated much earlier — during data collection, integration, or transformation. Before
    we reach any conclusion, we must document every system involved.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Client Scenario
# ---------------------------------------------------

st.subheader("🗒️ Client Scenario")

st.markdown("""
<div class="exl6-glass">
<b style="color:#b0005b;">Why Excelra is mapping the enterprise landscape now:</b>
<p style="font-size:0.88rem;color:#5a1336;margin-top:8px;">
The client believes their AI platform is failing. Excelra suspects the issue may have
originated much earlier — during data collection, integration, or transformation. Before
we reach any conclusion, we must document every system involved.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Enterprise Architecture Flow
# ---------------------------------------------------

st.markdown("#### 🏗️ Enterprise Data Architecture")

st.markdown("""
<div class="exl6-flow">
    <div class="exl6-flow-step">Research Systems</div>
    <div class="exl6-flow-arrow">➜</div>
    <div class="exl6-flow-step">LIMS / ELN</div>
    <div class="exl6-flow-arrow">➜</div>
    <div class="exl6-flow-step">Data Integration Layer</div>
    <div class="exl6-flow-arrow">➜</div>
    <div class="exl6-flow-step">Enterprise Data Repository</div>
    <div class="exl6-flow-arrow">➜</div>
    <div class="exl6-flow-step">Analytics Platform</div>
    <div class="exl6-flow-arrow">➜</div>
    <div class="exl6-flow-step">AI Models</div>
    <div class="exl6-flow-arrow">➜</div>
    <div class="exl6-flow-step">Business Insights</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("🏗️", "Map the Landscape", "Identify every major system in the client's data ecosystem."),
    ("🔗", "Understand Connections", "See how systems connect and how data moves between them."),
    ("⚠️", "Spot Risk Points", "Recognize where integrity can break during data transfer."),
    ("📋", "Build the Foundation", "Create the evidence base for the full Data Integrity assessment."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl6-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Pharma_Data_Landscape 6.mp4")

# ---------------------------------------------------
# System Cards (dropdowns)
# ---------------------------------------------------

st.subheader("🖥️ Enterprise Systems in Scope")


def system_card(icon, name, purpose, data_type, business_value, excelra_review):
    with st.expander(f"{icon}  {name}"):
        st.markdown(f"""
        <div class="exl6-system-card" style="margin-bottom:0;">
            <div class="exl6-label">Purpose</div>
            <p>{purpose}</p>
            <div class="exl6-label">Type of Data Stored</div>
            <p>{data_type}</p>
            <div class="exl6-label">Business Value</div>
            <p>{business_value}</p>
            <div class="exl6-label">Why Excelra Reviews This System</div>
            <p>{excelra_review}</p>
        </div>
        """, unsafe_allow_html=True)


system_card(
    "🧫", "LIMS — Laboratory Information Management System",
    "Manages laboratory workflows, samples, tests, and results end-to-end.",
    "Sample IDs, test requests, instrument results, analyst records, status logs.",
    "Single source of truth for all laboratory activities — batch release decisions depend on LIMS records.",
    "Excelra reviews LIMS to confirm that sample data was correctly registered, tested, and approved without undocumented changes.",
)

system_card(
    "📓", "ELN — Electronic Laboratory Notebook",
    "Replaces paper lab notebooks with a searchable, auditable digital record of experiments.",
    "Experimental observations, methods, raw data, researcher notes, signatures.",
    "Enables scientists to document, search, and share experimental records with full traceability.",
    "Excelra reviews ELN records to verify that experimental data aligns with what was subsequently registered in LIMS or other downstream systems.",
)

system_card(
    "🧬", "Clinical Database",
    "Stores structured clinical trial data including patient records, endpoints, and adverse events.",
    "Subject identifiers, efficacy and safety data, protocol deviations, clinical outcomes.",
    "Underpins regulatory submissions — every data point in a clinical study report traces back here.",
    "Excelra assesses whether clinical data was captured, transferred, and stored with complete traceability and in line with the approved protocol.",
)

system_card(
    "📚", "Scientific Literature Database",
    "Aggregates published research, compound data, and scientific evidence from external sources.",
    "Publications, compound properties, biological activity data, patent records.",
    "Feeds AI models and drug discovery pipelines with context from the broader scientific landscape.",
    "Excelra reviews how literature data is curated and standardized before integration — inconsistent curation is a common hidden source of AI inconsistency.",
)

system_card(
    "🔄", "Data Integration Platform / ETL Layer",
    "Extracts data from source systems, transforms it into a standardized format, and loads it into repositories.",
    "Transformation logs, mapping rules, error records, pipeline configuration.",
    "The connective tissue between all other systems — every data point passes through here at least once.",
    "Excelra focuses heavily on the integration layer because undocumented transformations here are the most common cause of downstream AI inconsistency.",
)

system_card(
    "🏛️", "Enterprise Data Repository / Data Lake",
    "Central storage for all integrated scientific and business data across the organization.",
    "Structured and unstructured scientific records, clinical data, molecular data, metadata.",
    "Makes data available to analytics and AI teams without requiring direct access to source systems.",
    "Excelra verifies that data loaded into the repository matches its source — any divergence here represents an integrity gap.",
)

system_card(
    "📊", "Analytics & AI Platform",
    "Consumes integrated data to produce predictions, dashboards, and research insights.",
    "Model inputs and outputs, feature datasets, prediction results, visualization reports.",
    "Delivers the business value of all upstream data work — the final consumer of the entire data journey.",
    "Excelra reviews this platform last, because inconsistent outputs here are usually symptoms of issues introduced much earlier in the journey.",
)

# ---------------------------------------------------
# Concept Cards
# ---------------------------------------------------

st.subheader("🔁 Explore Key Concepts")

fc1, fc2 = st.columns(2)

with fc1:
    with st.expander("🤔  What is Metadata Flow?"):
        st.markdown("""
**Definition:** Metadata flow is the movement of descriptive information (who created data,
when, using which system, at what version) alongside actual data as it travels through
enterprise systems.

**Business Role:** Without metadata flowing alongside the data itself, downstream systems
and reviewers can't tell where a value came from, when it was created, or whether it's
been changed.

**Excelra Example:** When a LIMS record is transferred to the data repository, the
analyst name, instrument ID, timestamp, and method version must all travel with it —
not just the result value.
""")

with fc2:
    with st.expander("🤔  What is a Data Pipeline?"):
        st.markdown("""
**Definition:** A data pipeline is the automated sequence of steps that moves, transforms,
and loads data from source systems to its destination — with validation checks at each stage.

**Business Role:** Pipelines are what make it possible to move data reliably at scale across
an enterprise. But a silent failure in any step can corrupt or drop records with no
visible error.

**Excelra Example:** The client's nightly pipeline pulls new compound bioactivity results,
applies unit standardization, and loads them into the AI training dataset. A bug in the
standardization step produced subtly different values — causing the AI model to behave
differently on data processed after the bug was introduced.
""")

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl6-notebook">📌 Which system creates this data originally?</div>
<div class="exl6-notebook">📌 Which system stores it after creation?</div>
<div class="exl6-notebook">📌 Which system transforms it — and is every transformation logged?</div>
<div class="exl6-notebook">📌 Which system ultimately consumes it for AI or business decisions?</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Excelra's Assessment Perspective
# ---------------------------------------------------

st.subheader("🔗 Enterprise Data Value Chain")

st.markdown("""
| Stage | System | Responsible Stakeholder |
|---|---|---|
| Scientific Research | ELN / Lab instruments | Research Scientist |
| Data Generation | LIMS | Laboratory Analyst |
| Enterprise Systems | Clinical DB / Literature DB | Data Engineer |
| Data Integration | ETL / Integration Platform | Data Engineer + QA |
| Validation | Data Repository | Quality Assurance |
| Analytics | Analytics Platform | Data Analyst / Bioinformatician |
| AI | AI Model Platform | Data Scientist |
| Business Decisions | Dashboards / Reports | Business Users + Leadership |
""")

st.success("""
👩‍💼 **Maya:** At every hand-off between systems, data can be silently altered, truncated,
or mis-mapped. Excelra's role is to verify each of these transitions and confirm that the
data arriving at the AI platform still faithfully represents what was observed at the source.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module6_show_completion is True.
# XP and Badge are NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module6_show_completion", False):

    st.balloons()

    st.success("🎉 Enterprise Data Landscape Verified!")

    st.markdown("""
    <div class="exl6-deliverable">
        <span class="exl6-ev-badge">📂 EVIDENCE ID: E-006</span>
        <h4>🗺️ Enterprise Data Landscape Map</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        You have successfully documented the client's enterprise systems, identified where
        scientific data is created, stored, transformed, and consumed, and established the
        foundation required for the Data Integrity assessment.
        <br><br>
        <b>Key Finding:</b><br>
        The client's data passes through seven distinct systems before reaching the AI platform.
        Excelra has flagged the ETL / Integration Layer and the Data Repository as the highest-risk
        stages — both require detailed lineage verification in the next phase.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="exl6-badge-block">
        <div class="exl6-badge-icon">🥈</div>
        <div class="exl6-badge-name">Badge 2 Unlocked — Data Integrity Detective</div>
        <div class="exl6-badge-desc">
        You have completed the discovery phase of the engagement: business context, process map,
        terminology, stakeholders, and the full enterprise data landscape. You are now equipped
        to move into the assessment phase.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 6 Completed

📂 Evidence Added: Enterprise Data Landscape Map

🥈 Badge 2 Earned: Data Integrity Detective

Investigation Progress: 6 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Apply industry Data Integrity standards to evaluate what controls should exist at each system in the landscape.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 7", use_container_width=True, type="primary"):
            st.session_state.module6_show_completion = False
            st.switch_page("pages/07_Module_7_Industry_Standards.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module6_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module6_show_completion = False
            st.rerun()

    st.stop()

# ---------------------------------------------------
# 🔐 EVIDENCE VERIFICATION
# 2 questions — 2-attempt hint → reveal.
# XP and Badge are ONLY awarded in the unlock button block below,
# and only when already_completed is False.
# ---------------------------------------------------

st.subheader("🔐 Evidence Verification")

st.caption(
    "👩‍💼 Maya: Before I add the Enterprise Data Landscape Map to your case file, apply what you've learned."
)

questions = [
    {
        "key": "m6_q1",
        "prompt": "1️⃣ The client's AI model begins producing inconsistent outputs. "
                  "According to Excelra's methodology, which system should be investigated first?",
        "options": [
            "The AI model itself, since that's where the inconsistency is visible",
            "The ETL / Integration Layer, because undocumented transformations here are the most common root cause",
            "The analytics dashboards, since they display the results",
            "The ELN, since scientists enter data there",
        ],
        "answer": "The ETL / Integration Layer, because undocumented transformations here are the most common root cause",
        "hint": "Maya said the issue is rarely in the AI model. Think about which system sits between source data and the AI platform and is most likely to silently alter data.",
        "explanation": "Excelra's methodology starts with data journey mapping, not the end system. The ETL/Integration Layer is where data is most frequently transformed without adequate documentation — making it the highest-risk stage for silent integrity failures.",
        "why_it_matters": "This is exactly the approach Excelra is taking on this engagement — the AI platform is the symptom, not the cause.",
    },
    {
        "key": "m6_q2",
        "prompt": "2️⃣ A value in the Enterprise Data Repository does not match the original LIMS record. "
                  "Which concept explains why Excelra can identify this discrepancy?",
        "options": [
            "Model Explainability",
            "Data Lineage — because each value can be traced back to its original source",
            "Feature Engineering",
            "Version Control of the ELN",
        ],
        "answer": "Data Lineage — because each value can be traced back to its original source",
        "hint": "Think about the concept from Module 3 that lets Excelra follow a data point through every system it passed through.",
        "explanation": "Data Lineage documents where every value came from and every transformation it went through. Without it, a discrepancy between two systems has no traceable explanation.",
        "why_it_matters": "Building data lineage across this client's seven-system landscape is the core deliverable Excelra will produce before making any root cause recommendation.",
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
    if st.button("🔓 Unlock Enterprise Data Landscape Map", use_container_width=True):

        st.toast("📂 Enterprise Data Landscape Map added to your case file.")
        st.toast("⭐ +25 XP Earned")
        st.toast("🥈 Badge 2 — Data Integrity Detective Unlocked!")

        # --- XP and Badge awarded ONCE only ---
        st.session_state.completed_modules.append(6)
        st.session_state.current_module = 7
        st.session_state.xp += 25

        if "Data Integrity Detective" not in st.session_state.badges:
            st.session_state.badges.append("Data Integrity Detective")

        if "Enterprise Data Landscape Map" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Enterprise Data Landscape Map")

        save_progress(st.session_state["user_id"])

        st.session_state.module6_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP or badges will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 7", use_container_width=True, type="primary"):
            st.switch_page("pages/07_Module_7_Industry_Standards.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")