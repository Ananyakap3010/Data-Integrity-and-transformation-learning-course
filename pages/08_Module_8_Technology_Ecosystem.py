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
    page_title="Module 8 – Digital Transformation & Technology Assessment",
    page_icon="💻",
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

for _q in ["m8_q1", "m8_q2"]:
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

already_completed = 8 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl8-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl8-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl8-status{ color:green; font-weight:bold; }
.exl8-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
    transition:transform .15s ease, box-shadow .15s ease;
}
.exl8-glass:hover{
    transform:translateY(-3px);
    box-shadow:0 10px 22px rgba(176,0,91,0.12);
}
.exl8-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl8-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl8-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl8-tech-card{
    background:rgba(255,255,255,0.65);
    border:1px solid #f3b8d4;
    border-radius:16px;
    padding:18px;
    margin-bottom:14px;
}
.exl8-tech-card .exl8-tech-name{
    color:#b0005b;
    font-weight:700;
    font-size:1.0rem;
    margin-bottom:6px;
}
.exl8-tech-card .exl8-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.76rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl8-tech-card p{
    font-size:0.87rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl8-risk{
    background:linear-gradient(135deg,#fff5f9,#fff);
    border-left:4px solid #e8639f;
    border-radius:10px;
    padding:12px 16px;
    margin-bottom:10px;
    font-size:0.87rem;
    color:#5a1336;
}
.exl8-notebook{
    background:#fff3c4;
    border-radius:8px;
    padding:14px 18px;
    box-shadow:3px 4px 10px rgba(0,0,0,0.1);
    transform:rotate(-0.5deg);
    margin-bottom:12px;
    font-size:0.9rem;
    color:#5a4500;
}
.exl8-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl8-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl8-ev-badge{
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
<div class="exl8-hero">
<h2>⚙️ Mission 8: Digital Transformation & Technology Assessment</h2>
<span class="exl8-status">● Engagement Active — Technology Ecosystem Review</span>
<hr>
<p style="color:#5a1336;">
The Compliance Assessment is complete. Now Excelra turns to the technology layer: how does
the client's data actually move through digital systems, and does that technology support
trusted, traceable, AI-ready data — or introduce new risks at every step?
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(8 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
✅ Engagement Kickoff Complete

✅ Business Understanding Complete

✅ Process Discovery Complete

✅ Terminology Foundation Complete

✅ Stakeholder Discovery Complete

✅ Enterprise Data Landscape Mapped

✅ Compliance Assessment Complete

🟢 Digital Transformation & Technology Assessment In Progress

⬜ Root Cause Analysis

⬜ Recommendations
"""
st.code(timeline)

# ---------------------------------------------------
# Maya Briefing
# ---------------------------------------------------

col_a, col_b = st.columns([1, 2])

with col_a:
    st.markdown("""
    <div class="exl8-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl8-glass">
    We've assessed the client's business, stakeholders, enterprise systems, and compliance
    posture. Now we need to understand how technology actually transforms data as it moves
    through the organisation.
    <br><br>
    The AI platform is not the only technology involved. Scientific data passes through
    clinical systems, lab systems, literature databases, ETL pipelines, cloud repositories,
    and analytics platforms — before it ever reaches an AI model.
    <br><br>
    Today's mission is to identify how each technology contributes to a trusted digital
    ecosystem — and where it introduces risk.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Practical Client Scenario
# ---------------------------------------------------

st.subheader("🗒️ Client Scenario")

st.markdown("""
<div class="exl8-glass">
<b style="color:#b0005b;">What Excelra discovered about this client's current state:</b>
<p style="font-size:0.88rem;color:#5a1336;margin-top:8px;">
The client's data originates from four sources: clinical systems, laboratory instruments,
literature databases, and public scientific databases. Before reaching the analytics
platform, it is manually copied into shared spreadsheets by different team members.
<br><br>
Maya to the team: <i>"Every manual transfer increases the risk of human error. A value
copied incorrectly, a row dropped, a unit mis-converted — none of these are visible to
the downstream AI model. Before recommending improvements, Excelra must evaluate whether
the transformation pipeline itself can be trusted."</i>
<br><br>
This is what Digital Transformation solves.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Digital Transformation Value Chain
# ---------------------------------------------------

st.markdown("#### 🔄 Digital Transformation Value Chain")

st.markdown("""
<div class="exl8-flow">
    <div class="exl8-flow-step">Scientific Data Sources</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">Data Collection</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">Data Validation</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">ETL & Transformation</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">Enterprise Repository</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">Analytics Platform</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">AI / ML</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">Business Intelligence</div>
    <div class="exl8-flow-arrow">➜</div>
    <div class="exl8-flow-step">Scientific Decisions</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")

o1, o2, o3, o4 = st.columns(4)
objectives = [
    ("⚙️", "Map the Tech", "Understand each technology's role in the data value chain."),
    ("🔗", "See the Risks", "Identify where technology introduces Data Integrity risk."),
    ("🤖", "AI Readiness", "Understand what makes data truly ready for AI and ML."),
    ("📋", "Assess & Improve", "Build the evidence for the Digital Transformation Assessment."),
]
for col, (icon, title, desc) in zip([o1, o2, o3, o4], objectives):
    col.markdown(f"""
    <div class="exl8-glass" style="min-height:150px;">
        <div style="font-size:1.5rem;">{icon}</div>
        <b style="color:#b0005b;">{title}</b>
        <p style="font-size:0.85rem;color:#5a1336;">{desc}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Pharma_Digital_Transformation.mp4")

# ---------------------------------------------------
# Technology Cards
# ---------------------------------------------------

st.subheader("🖥️ Technologies in Scope")


def tech_card(icon, name, purpose, business_value, di_role, excelra_eval, risk):
    with st.expander(f"{icon}  {name}"):
        st.markdown(f"""
        <div class="exl8-tech-card" style="margin-bottom:0;">
            <div class="exl8-label">Purpose</div>
            <p>{purpose}</p>
            <div class="exl8-label">Business Value</div>
            <p>{business_value}</p>
            <div class="exl8-label">Role in Data Integrity</div>
            <p>{di_role}</p>
            <div class="exl8-label">How Excelra Evaluates It</div>
            <p>{excelra_eval}</p>
            <div class="exl8-label">Data Integrity Risk If Poorly Implemented</div>
            <p>{risk}</p>
        </div>
        """, unsafe_allow_html=True)


tech_card(
    "🔄", "ETL Pipelines (Extract, Transform, Load)",
    "Automatically extracts data from source systems, applies transformation rules to standardize it, and loads it into a target system.",
    "Replaces manual spreadsheet copying — eliminating the single largest source of human error in the client's current workflow.",
    "Every transformation step must be logged with metadata so the lineage of every value can be traced from source to destination.",
    "Excelra reviews ETL pipeline code, transformation logic, and logs to verify that every step is documented, validated, and audit-trailed.",
    "An undocumented transformation rule silently converts units incorrectly. The AI model trains on the wrong values for months before anyone notices.",
)

tech_card(
    "☁️", "Cloud Platforms",
    "Provide scalable, on-demand computing infrastructure for storing and processing large volumes of scientific data.",
    "Enable the client to handle the data volumes generated by Drug Discovery, Clinical Research, and AI workloads without physical infrastructure constraints.",
    "Cloud platforms must be configured with appropriate access controls, encryption, and audit logging to meet pharmaceutical compliance requirements.",
    "Excelra assesses whether the client's cloud configuration meets GxP and 21 CFR Part 11 requirements — particularly around access control and audit trail availability.",
    "A misconfigured cloud bucket allows broad read/write access. Unauthorized changes to stored datasets go undetected because audit logging was not enabled.",
)

tech_card(
    "🔌", "APIs (Application Programming Interfaces)",
    "Enable different systems to communicate and exchange data automatically without manual intervention.",
    "Allow the client's LIMS, ELN, clinical database, and analytics platforms to share data in real time rather than through scheduled manual exports.",
    "API calls must be logged and validated — data transferred via an API without error checking is a silent integrity risk.",
    "Excelra tests whether API integrations include validation logic, error handling, and logging at every data exchange point.",
    "An API between the LIMS and the analytics platform silently drops records when the source system is under load. The analytics platform receives an incomplete dataset with no error reported.",
)

tech_card(
    "🏛️", "Data Lakes",
    "Centralized repositories that store large volumes of raw, unprocessed data from multiple sources in its native format.",
    "Give the client a single location for all scientific, clinical, and operational data — making it available for analytics and AI without moving it repeatedly.",
    "Data lakes must have governance policies and metadata tagging to remain useful — without these they become 'data swamps' where no one can find or trust anything.",
    "Excelra assesses whether the client's data lake has enforced metadata standards, data lineage tracking, and access controls — or whether it has grown organically without governance.",
    "A data lake without metadata standards makes it impossible to determine which version of a dataset was used to train a given AI model.",
)

tech_card(
    "🗄️", "Data Warehouses",
    "Structured repositories that store processed, validated, and integrated data optimized for business intelligence and reporting.",
    "Provide the client's leadership and analytics teams with clean, reliable data for dashboards and reports without accessing raw source systems.",
    "Data warehouses contain the 'single version of the truth' — but only if the ETL process feeding them is validated and controlled.",
    "Excelra verifies that data entering the warehouse has passed through validation rules and that every load event is logged with a timestamp and source reference.",
    "A warehouse loaded from an unvalidated ETL process contains subtly incorrect aggregations that propagate into every downstream report and dashboard.",
)

tech_card(
    "🤖", "AI & Machine Learning Platforms",
    "Environments where AI models are trained, validated, versioned, and deployed on scientific and business data.",
    "Enable the client to generate predictions, classify compounds, identify clinical patterns, and accelerate drug discovery at scale.",
    "AI models are only as trustworthy as the data that trained them. Model outputs cannot be validated without traceability back to the training data.",
    "Excelra evaluates whether model training runs are versioned, whether training datasets are documented, and whether the model's predictions can be explained in terms of its inputs.",
    "A model retrained on a new batch of data produces different results. Without versioning, the team cannot determine whether the change came from new data, a new hyperparameter, or a code change.",
)

tech_card(
    "📊", "Metadata Management Platforms",
    "Systems that capture, store, and manage descriptive information about data assets across the enterprise.",
    "Make every dataset discoverable, understandable, and trustworthy — essential for AI teams who need to know what data they're working with.",
    "Metadata is what allows compliance teams to answer: when was this data created, by whom, using what method, and has it changed since?",
    "Excelra checks whether every major data asset in the client's landscape has registered, complete, and current metadata — and whether metadata itself is audit-trailed.",
    "A Data Scientist trains an AI model on a dataset with no metadata. Six months later, a regulatory auditor asks when the data was collected and what method was used. Nobody can answer.",
)

tech_card(
    "⚡", "Workflow Automation",
    "Software that automates repetitive processes — routing documents for review, triggering validations, sending notifications — without human intervention.",
    "Eliminates manual hand-offs between systems and teams that introduce delays, inconsistencies, and undocumented steps.",
    "Automated workflows create a consistent, auditable path for every data record — reducing reliance on individuals doing the right thing every time.",
    "Excelra maps which client workflows are still manual and quantifies the Data Integrity risk each one introduces, then recommends where automation would have the highest impact.",
    "A manually routed dataset waits in an analyst's inbox for three days. When it's finally processed, the timestamp no longer reflects when the data was generated — an ALCOA+ violation.",
)

# ---------------------------------------------------
# Flip cards
# ---------------------------------------------------

st.subheader("🔁 Explore Key Concepts")

fc1, fc2, fc3 = st.columns(3)

with fc1:
    with st.expander("🤔 What is Digital Transformation?"):
        st.markdown("""
**Definition:** Digital Transformation is the process of replacing manual, paper-based,
or siloed processes with integrated, automated, and governed digital workflows.

**Business example:** The client replaces manual spreadsheet copying with an automated
ETL pipeline that logs every transformation, validates every value, and loads clean data
into the central repository — without human intervention.

**Why Excelra cares:** Digital Transformation is not about adopting technology for its
own sake. It's about building a data ecosystem that is more reliable, traceable, and
auditable than the manual processes it replaces.
""")

with fc2:
    with st.expander("🤔 What makes data truly AI-ready?"):
        st.markdown("""
**Definition:** AI-ready data is data that is clean, consistently formatted, fully
labelled with metadata, traceable to its source, and validated before it enters a
training pipeline.

**Business example:** A compound bioactivity dataset is AI-ready when: units are
standardized, every record has a source ID and timestamp, duplicates are resolved,
and the dataset version is locked and documented before training begins.

**Why Excelra cares:** The client's AI inconsistency issue is a direct result of data
that entered the model without passing through these checks.
""")

with fc3:
    with st.expander("🤔 What is Data Integration?"):
        st.markdown("""
**Definition:** Data Integration is the process of combining data from multiple source
systems into a unified, consistent view.

**Business example:** The client integrates data from clinical systems, LIMS, ELN, and
literature databases into a single enterprise repository — so AI models and analytics
teams work from one consistent source of truth.

**Why Excelra cares:** Integration points are where most silent Data Integrity failures
occur — values mis-matched, records dropped, formats misread. Excelra reviews every
integration step in the chain.
""")

# ---------------------------------------------------
# Where integrity can be lost
# ---------------------------------------------------

st.subheader("⚠️ Where Integrity Can Be Lost")

st.markdown("""
<div class="exl8-risk">❌ <b>Manual data copying</b> — Human error introduces values that cannot be traced to the original source.</div>
<div class="exl8-risk">❌ <b>Unvalidated ETL transformations</b> — Silent logic errors alter values without any visible failure.</div>
<div class="exl8-risk">❌ <b>APIs without error handling</b> — Records dropped during transfer leave gaps no one detects.</div>
<div class="exl8-risk">❌ <b>Ungoverned data lakes</b> — Without metadata and lineage, datasets become untrustworthy even if their values are correct.</div>
<div class="exl8-risk">❌ <b>Unversioned AI models</b> — Changing results cannot be traced to a specific data or code change.</div>
<div class="exl8-risk">❌ <b>Manual workflows</b> — Timestamps no longer reflect when data was generated, violating ALCOA+ Contemporaneous.</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Excelra's Assessment Perspective
# ---------------------------------------------------

st.subheader("🔍 How Excelra Evaluates the Technology Layer")

st.markdown("""
| Assessment Area | Excelra Question |
|---|---|
| Manual processes | Where are humans copying or transforming data without a system log? |
| Automated workflows | Are automated steps validated, version-controlled, and audit-trailed? |
| System integrations | Does every API and ETL step include error handling and logging? |
| Enterprise technologies | Are systems configured to GxP and 21 CFR Part 11 standards? |
| AI readiness | Can every model prediction be traced back to a versioned, validated dataset? |
""")

# ---------------------------------------------------
# Investigation Notebook
# ---------------------------------------------------

st.subheader("🗒️ Investigation Notebook")

st.markdown("""
<div class="exl8-notebook">📌 Which technology validates data before it enters the repository?</div>
<div class="exl8-notebook">📌 Which technology transforms data — and is every transformation logged?</div>
<div class="exl8-notebook">📌 Which technology stores the trusted, integrated version of the data?</div>
<div class="exl8-notebook">📌 Where in this client's pipeline can integrity be lost without anyone noticing?</div>
""", unsafe_allow_html=True)

st.success("""
👩‍💼 **Maya:** Digital Transformation is not about replacing people — it's about building
systems that are more reliable, traceable, and consistent than the manual processes they
replace. Every technology we've reviewed today either strengthens or weakens Data Integrity
depending on how it's implemented and governed.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module8_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module8_show_completion", False):

    st.balloons()

    st.success("🎉 Digital Transformation Assessment Verified!")

    st.markdown("""
    <div class="exl8-deliverable">
        <span class="exl8-ev-badge">📂 EVIDENCE ID: E-008</span>
        <h4>⚙️ Digital Transformation Assessment</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        You have assessed the client's technology ecosystem, identified how scientific data
        moves through digital platforms, and documented opportunities to improve automation,
        integration, traceability, and AI readiness while maintaining Data Integrity.
        <br><br>
        <b>Key Finding:</b><br>
        The client's highest-risk technology gap is the manual spreadsheet transfer step
        between source systems and the analytics platform. Replacing this with a validated,
        logged ETL pipeline would eliminate the most likely source of the AI inconsistency
        and bring the client into compliance with ALCOA+ Contemporaneous and 21 CFR Part 11
        audit trail requirements.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 8 Completed

📂 Evidence Added: Digital Transformation Assessment

Investigation Progress: 8 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Identify the operational challenges that commonly contribute to Data Integrity incidents even in technologically advanced organisations.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 9", use_container_width=True, type="primary"):
            st.session_state.module8_show_completion = False
            st.switch_page("pages/09_Module9.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module8_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module8_show_completion = False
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
    "👩‍💼 Maya: Before I add the Digital Transformation Assessment to your case file, apply what you've learned."
)

questions = [
    {
        "key": "m8_q1",
        "prompt": "1️⃣ A client manually copies scientific data between systems before AI processing. "
                  "Which Digital Transformation improvement would most reduce Data Integrity risk?",
        "options": [
            "Replacing the AI model with a simpler algorithm",
            "Implementing a validated ETL pipeline with transformation logging and audit trails",
            "Asking analysts to double-check their copy-paste work",
            "Moving all data to a cloud platform without any other changes",
        ],
        "answer": "Implementing a validated ETL pipeline with transformation logging and audit trails",
        "hint": "Think about which technology eliminates the manual transfer step entirely while also creating a documented, auditable record of every transformation.",
        "explanation": "A validated ETL pipeline automates the transfer, applies standardized transformation rules, logs every step, and creates an audit trail — replacing the most error-prone part of the client's current workflow.",
        "why_it_matters": "This is the primary recommendation Excelra will make in the Digital Transformation Assessment for this client.",
    },
    {
        "key": "m8_q2",
        "prompt": "2️⃣ An AI model begins producing different results after a data update, "
                  "but the team cannot identify whether the change came from new data, a new "
                  "model version, or a code change. Which technology practice would have "
                  "prevented this situation?",
        "options": [
            "Using a larger data lake with more storage",
            "Versioning both the training dataset and the model, with each run fully documented",
            "Running the model on a cloud platform instead of on-premise",
            "Increasing the number of analysts reviewing the output",
        ],
        "answer": "Versioning both the training dataset and the model, with each run fully documented",
        "hint": "Think about which practice allows a team to pinpoint exactly what changed between two model runs — the data, the code, or the configuration.",
        "explanation": "Without versioning, it is impossible to isolate the cause of a model behaviour change. Versioning datasets and models means every run can be reproduced and compared against a known baseline.",
        "why_it_matters": "This is the AI readiness gap Excelra identified in this client's platform — the root cause of the inconsistent outputs that triggered the entire engagement.",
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
    if st.button("🔓 Unlock Digital Transformation Assessment", use_container_width=True):

        st.toast("📂 Digital Transformation Assessment added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(8)
        st.session_state.current_module = 9
        st.session_state.xp += 25

        if "Digital Transformation Assessment" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Digital Transformation Assessment")

        save_progress(st.session_state["user_id"])

        st.session_state.module8_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 9", use_container_width=True, type="primary"):
            st.switch_page("pages/09_Module_9_Current_Challenges.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")