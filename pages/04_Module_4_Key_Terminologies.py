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
    page_title="Module 4 – Key Terminologies",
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

for _q in ["m4_q1", "m4_q2"]:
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

already_completed = 4 in st.session_state.completed_modules

# ---------------------------------------------------
# Shared styles
# ---------------------------------------------------

st.markdown("""
<style>
.exl4-hero{
    background:linear-gradient(135deg,#ffe8f2 0%,#fff8fc 60%,#ffeef6 100%);
    padding:38px 34px;
    border-radius:22px;
    border:1px solid #f8bfd7;
    margin-bottom:22px;
    box-shadow:0 8px 24px rgba(176,0,91,0.08);
}
.exl4-hero h2{ color:#b0005b; margin-bottom:4px; }
.exl4-status{ color:green; font-weight:bold; }
.exl4-glass{
    background:rgba(255,255,255,0.55);
    backdrop-filter:blur(10px);
    border:1px solid rgba(248,191,215,0.8);
    border-radius:18px;
    padding:20px;
    margin-bottom:14px;
}
.exl4-flow{
    display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin:18px 0;
}
.exl4-flow-step{
    background:linear-gradient(135deg,#fff,#fff0f7);
    border:1px solid #f3b8d4;
    border-radius:14px;
    padding:10px 16px;
    font-weight:600;
    color:#b0005b;
    font-size:0.82rem;
    white-space:nowrap;
}
.exl4-flow-arrow{ color:#e8639f; font-weight:bold; }
.exl4-category-header{
    background:linear-gradient(135deg,#fff0f7,#fff);
    border-left:5px solid #e8639f;
    border-radius:10px;
    padding:10px 16px;
    margin:22px 0 12px 0;
    font-weight:700;
    color:#b0005b;
    font-size:1.05rem;
}
.exl4-label{
    color:#9c1b5c;
    font-weight:700;
    font-size:0.78rem;
    text-transform:uppercase;
    letter-spacing:0.03em;
    margin-top:8px;
}
.exl4-term-body p{
    font-size:0.88rem;
    color:#5a1336;
    margin:2px 0 0 0;
}
.exl4-deliverable{
    background:linear-gradient(135deg,#fff7fb,#ffeaf3);
    border:2px solid #e8639f;
    border-radius:18px;
    padding:24px;
    margin-top:10px;
}
.exl4-deliverable h4{ color:#b0005b; margin-bottom:6px; }
.exl4-ev-badge{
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
<div class="exl4-hero">
<h2>📖 Mission 4: The Language of the Engagement</h2>
<span class="exl4-status">● Engagement Active — Terminology Foundation</span>
<hr>
<p style="color:#5a1336;">
Process discovery is complete. Before Excelra integrates, validates, or transforms a single
record for this client, every consultant on the team must speak the client's language.
</p>
</div>
""", unsafe_allow_html=True)

if already_completed:
    st.info("📌 This module has already been completed. You are reviewing the content. No additional XP will be awarded.")

st.progress(4 / 12)

st.subheader("🕒 Engagement Timeline")
timeline = """
✅ Engagement Kickoff Complete

✅ Business Understanding Complete

✅ Process Discovery Complete

🟢 Terminology Foundation In Progress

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
    <div class="exl4-glass" style="text-align:center;">
        <div style="font-size:2.2rem;">👩‍💼</div>
        <b style="color:#b0005b;">Maya</b><br>
        <span style="font-size:0.85rem;color:#7a1145;">Senior Data Integrity Consultant<br>Excelra</span>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div class="exl4-glass">
    Before Excelra begins integrating, validating, or transforming this client's data, every
    consultant must speak their language.
    <br><br>
    This client uses hundreds of scientific and business terms across Drug Discovery,
    Clinical Research, Data Engineering, Data Integrity, and AI. If we misunderstand even
    one of them, everything we build downstream becomes unreliable.
    <br><br>
    For example: the client uses the term <i>"Compound"</i>, while another team refers to the
    same entity as <i>"Molecule"</i>. Before integrating data, Excelra standardizes terminology
    so every stakeholder interprets the data the same way.
    <br><br>
    Today's mission is to build the project's shared terminology foundation — your data
    dictionary for this engagement.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------
# Mission Objectives
# ---------------------------------------------------

st.subheader("🎯 Mission Objectives")
st.markdown("""
By the end of this mission you will be able to:

✅ Explain key Life Sciences, Clinical Research, and Drug Discovery terminology.

✅ Explain key Data Engineering and Data Integrity terminology.

✅ Explain key AI & Digital Transformation terminology.

✅ Recognize where each term is used within Excelra projects, and why it matters.
""")

# ---------------------------------------------------
# Video
# ---------------------------------------------------

st.subheader("🎥 Mission Briefing")
st.video("assets/videos/Data_Integrity_Journey mod 4.mp4")

# ---------------------------------------------------
# Value Chain
# ---------------------------------------------------

st.subheader("🔗 Why Terminology Consistency Matters")

st.markdown("""
<div class="exl4-flow">
    <div class="exl4-flow-step">Research</div>
    <div class="exl4-flow-arrow">➜</div>
    <div class="exl4-flow-step">Scientific Terminology</div>
    <div class="exl4-flow-arrow">➜</div>
    <div class="exl4-flow-step">Standardized Vocabulary</div>
    <div class="exl4-flow-arrow">➜</div>
    <div class="exl4-flow-step">Data Integration</div>
    <div class="exl4-flow-arrow">➜</div>
    <div class="exl4-flow-step">Analytics</div>
    <div class="exl4-flow-arrow">➜</div>
    <div class="exl4-flow-step">AI</div>
    <div class="exl4-flow-arrow">➜</div>
    <div class="exl4-flow-step">Business Decisions</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="exl4-glass">
At every stage of this chain, an inconsistent term — the same entity called something
different by two teams — can break data integration, distort analytics, and feed bad
inputs into AI models long before anyone notices. Standardizing vocabulary early is what
keeps the entire chain trustworthy.
</div>
""", unsafe_allow_html=True)

# =====================================================
# TERMINOLOGY — full glossary, grouped by category
# NOW RENDERED AS DROPDOWNS (st.expander) to keep the
# page short. Content is preserved exactly, not shortened.
# =====================================================

st.subheader("📚 Project Terminology Reference")
st.caption("👩‍💼 Maya: Work through every category below — this becomes our shared data dictionary for the engagement. Click a term to expand it.")


def term_expander(name, definition, where_used, why_it_matters, example):
    where_html = "".join(f"<p>• {w}</p>" for w in where_used)
    with st.expander(f"🔹 {name}"):
        st.markdown(f"""
        <div class="exl4-term-body">
        <div class="exl4-label">Definition</div>
        <p>{definition}</p>
        <div class="exl4-label">Where Excelra Encounters It</div>
        {where_html}
        <div class="exl4-label">Why It Matters</div>
        <p>{why_it_matters}</p>
        <div class="exl4-label">Example</div>
        <p>{example}</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- Drug Discovery ----------------

st.markdown('<div class="exl4-category-header">🧬 Drug Discovery</div>', unsafe_allow_html=True)

term_expander(
    "Molecule",
    "A molecule is the smallest unit of a chemical compound that retains its chemical properties.",
    ["Drug Discovery datasets", "Chemical databases", "AI prediction pipelines"],
    "If molecule identifiers are inconsistent across systems, AI models and downstream analytics may produce incorrect associations.",
    "Researchers identify Molecule X as a candidate. The same molecule may be logged under a different ID in the client's chemical database — Excelra reconciles the two before integration.",
)

term_expander(
    "Compound",
    "A compound is a substance formed from two or more chemical elements, often used interchangeably with 'molecule' in different client teams.",
    ["Chemistry registration systems", "Drug Discovery datasets", "Screening reports"],
    "Teams often use 'Compound' and 'Molecule' to mean the same entity. Without standardization, integration logic can treat them as different records.",
    "The client's chemistry team logs 'Compound 47B', while the AI team's dataset lists the same entity as 'Molecule 47B'. Excelra maps both to one canonical ID.",
)

term_expander(
    "Protein Target",
    "A protein target is a specific protein in the body that a drug is designed to interact with to produce a therapeutic effect.",
    ["Target identification studies", "Molecular datasets", "AI candidate-screening models"],
    "Inconsistent target naming across literature, lab systems, and AI pipelines can cause candidate molecules to be evaluated against the wrong biological target.",
    "Researchers identify Protein X as a potential therapeutic target. Experimental data, literature, and molecular datasets are integrated before AI models evaluate candidate molecules.",
)

term_expander(
    "Bioactivity",
    "Bioactivity describes the effect a substance has on a living organism or biological system, typically measured experimentally.",
    ["Assay results", "Screening datasets", "AI model training data"],
    "Bioactivity values feed directly into AI models that rank candidate molecules — inconsistent units or measurement methods can silently distort rankings.",
    "A compound shows 85% inhibition in one assay format but is recorded as '0.85' unitless in another system. Excelra standardizes the unit before integration.",
)

term_expander(
    "Assay",
    "An assay is a laboratory procedure used to measure the presence, amount, or biological activity of a substance.",
    ["Laboratory information systems (LIMS)", "Screening pipelines", "Bioactivity datasets"],
    "Different assay protocols can produce results that look comparable but aren't — context about the assay method is essential to interpret results correctly.",
    "Two labs run different assay protocols for the same compound and get different potency values. Excelra documents the protocol metadata so results aren't misread as conflicting.",
)

# ---------------- Clinical Research ----------------

st.markdown('<div class="exl4-category-header">🧪 Clinical Research</div>', unsafe_allow_html=True)

term_expander(
    "Clinical Trial",
    "A clinical trial is a research study conducted to evaluate the safety and effectiveness of a medical intervention in human subjects.",
    ["Clinical data management systems", "Regulatory submissions", "Real-world evidence platforms"],
    "Clinical trial data underpins regulatory approval — any integrity gap here has direct patient-safety and compliance consequences.",
    "A Phase II clinical trial evaluates a new compound's safety in 200 patients before it can advance to a larger Phase III study.",
)

term_expander(
    "Endpoint",
    "An endpoint is a measurable outcome used to determine whether a clinical trial's objective was achieved.",
    ["Trial protocols", "Statistical analysis plans", "Clinical study reports"],
    "If an endpoint is defined inconsistently between protocol documents and analysis datasets, trial conclusions can be questioned by regulators.",
    "A trial's primary endpoint is 'reduction in tumor size at 12 weeks' — every dataset and report must reference this exact same measurement.",
)

term_expander(
    "Adverse Event",
    "An adverse event is any unfavorable medical occurrence in a patient during a clinical trial, whether or not it is related to the treatment.",
    ["Pharmacovigilance systems", "Clinical safety databases", "Regulatory reporting"],
    "Incomplete or delayed adverse event records can mask a genuine safety signal, with serious patient-safety implications.",
    "A patient reports a headache during a trial. It's logged as an adverse event regardless of whether it's later linked to the treatment.",
)

term_expander(
    "Protocol",
    "A protocol is the formal document that defines a clinical trial's objectives, design, methodology, and statistical considerations.",
    ["Trial design documents", "Regulatory filings", "Site training materials"],
    "Every dataset, system, and team must operate against the same approved protocol version — protocol deviations are a major Data Integrity risk.",
    "A protocol specifies that blood samples must be collected within 30 minutes of dosing; deviations from this must be documented and explained.",
)

term_expander(
    "Subject",
    "A subject (or participant) is an individual enrolled in a clinical trial.",
    ["Clinical data management systems", "Enrollment records", "Trial reporting"],
    "Subject identifiers must remain consistent and de-identified correctly across every system the data passes through.",
    "Subject 'CT-014-0032' is tracked consistently across the enrollment system, the lab system, and the final clinical study report.",
)

# ---------------- Data Engineering ----------------

st.markdown('<div class="exl4-category-header">📊 Data Engineering</div>', unsafe_allow_html=True)

term_expander(
    "Metadata",
    "Metadata is information that describes other data — such as when, where, and how it was created.",
    ["LIMS and ELN systems", "Data integration pipelines", "Audit and compliance reviews"],
    "Metadata allows investigators and engineers to reconstruct exactly when, where, and how a piece of data was generated.",
    "A lab result of '98.7%' is meaningless on its own; metadata tells you it was generated by Instrument HPLC-04, by Analyst A, at 10:42 AM.",
)

term_expander(
    "ETL (Extract, Transform, Load)",
    "ETL is the process of extracting data from source systems, transforming it into a standardized format, and loading it into a target system.",
    ["Data integration pipelines", "Enterprise data warehouses", "Analytics platforms"],
    "Errors introduced during the 'Transform' step are one of the most common — and hardest to detect — sources of downstream data quality issues.",
    "Raw assay results are extracted from a LIMS, transformed into a standard unit format, then loaded into the client's central analytics warehouse.",
)

term_expander(
    "Data Pipeline",
    "A data pipeline is the automated sequence of steps that moves data from source systems to its final destination, often including transformation and validation.",
    ["Enterprise data infrastructure", "AI training data preparation", "Reporting systems"],
    "A break or silent error anywhere in the pipeline can produce incomplete or incorrect data without any visible failure.",
    "A nightly pipeline pulls new clinical trial records, validates them, and loads them into the dashboard used by the client's research leadership.",
)

term_expander(
    "Data Lineage",
    "Data lineage is the documented record of where data came from, every transformation it went through, and where it ends up.",
    ["Data governance frameworks", "Root cause investigations", "Regulatory audits"],
    "Without lineage, a discrepancy can't be traced back to its origin — investigators are left guessing instead of following evidence.",
    "Lineage shows that a flagged AI result traces back through three transformation steps to a single mis-mapped source field.",
)

term_expander(
    "Master Data",
    "Master data is the core, authoritative set of data shared and reused across an organization — such as standardized compound names or subject IDs.",
    ["Master data management (MDM) systems", "Cross-system integration projects"],
    "If master data isn't enforced, the same real-world entity ends up duplicated or mismatched across systems.",
    "The client maintains a master list of compound IDs so 'Compound 47B' and 'Molecule 47B' both resolve to one authoritative record.",
)

# ---------------- Data Integrity ----------------

st.markdown('<div class="exl4-category-header">🔒 Data Integrity</div>', unsafe_allow_html=True)

term_expander(
    "ALCOA+",
    "ALCOA+ is the set of principles that define trustworthy data: Attributable, Legible, Contemporaneous, Original, Accurate, plus Complete, Consistent, Enduring, and Available.",
    ["Quality and compliance reviews", "Regulatory audits", "Every Excelra Data Integrity assessment"],
    "ALCOA+ is the foundation Excelra uses to evaluate whether any given record — lab, clinical, or AI-derived — can be trusted.",
    "An auditor asks: who created this record (Attributable), is it the first version (Original), and can it still be retrieved (Available)?",
)

term_expander(
    "Audit Trail",
    "An audit trail is a secure electronic history of every significant action performed on a record — who changed it, what changed, when, and why.",
    ["Electronic laboratory systems", "Clinical data systems", "Root cause investigations"],
    "Without an audit trail, investigators cannot determine whether a record remains trustworthy after it was created.",
    "An audit trail shows a value was changed from 98.7% to 89.7% at 10:42 AM by Analyst A, with the reason logged as 'Calculation Correction'.",
)

term_expander(
    "Traceability",
    "Traceability is the ability to follow a single data point through every system and transformation it passed through, end to end.",
    ["Data lineage reviews", "Regulatory inspections", "Root cause analysis"],
    "Traceability is what allows an organization to prove a result is genuine, not just plausible.",
    "Excelra traces a flagged AI prediction back through integration, validation, and collection to the original instrument reading.",
)

term_expander(
    "Data Governance",
    "Data governance is the set of policies, roles, and processes an organization uses to manage the availability, usability, integrity, and security of its data.",
    ["Enterprise data strategy", "Compliance frameworks", "Cross-team data ownership models"],
    "Strong governance is what makes terminology standardization and data integrity enforceable, not just aspirational.",
    "The client establishes a governance policy requiring every new data source to be registered with a standardized name before integration.",
)

term_expander(
    "Version Control",
    "Version control is the practice of tracking and managing changes to documents, datasets, or code over time.",
    ["Protocol and SOP management", "Data pipeline code repositories", "Model and dataset versioning"],
    "Without version control, it becomes impossible to know which version of a protocol, dataset, or model produced a given result.",
    "A trial protocol is updated from v2.1 to v2.2; every downstream dataset and report must clearly reference which version it followed.",
)

# ---------------- AI & Digital Transformation ----------------

st.markdown('<div class="exl4-category-header">🤖 AI & Digital Transformation</div>', unsafe_allow_html=True)

term_expander(
    "AI Model",
    "An AI model is a system trained on data to recognize patterns and make predictions or decisions without being explicitly programmed for each scenario.",
    ["Drug candidate screening", "Clinical outcome prediction", "Research analytics platforms"],
    "An AI model is only as trustworthy as the data journey that produced its training and input data.",
    "An AI model trained on bioactivity data recommends which candidate molecules are most likely to succeed in further testing.",
)

term_expander(
    "Feature Engineering",
    "Feature engineering is the process of selecting and transforming raw data into the input variables ('features') an AI model uses to learn.",
    ["AI/ML model development", "Data science pipelines"],
    "Poorly engineered or inconsistent features can introduce hidden bias or noise that degrades model performance in ways that are hard to diagnose.",
    "Raw lab values are transformed into normalized features before being fed into a model predicting compound toxicity.",
)

term_expander(
    "Data Curation",
    "Data curation is the process of organizing, cleaning, and maintaining data so it remains accurate, accessible, and fit for use over time.",
    ["AI training dataset preparation", "Scientific data repositories"],
    "Curated data is what separates a reliable AI model from one trained on noisy, inconsistent inputs.",
    "Before training a new model, the client's data science team curates the dataset to remove duplicate and mislabeled records.",
)

term_expander(
    "Validation",
    "Validation is the process of confirming that data, a system, or a model performs as intended and produces accurate, reliable results.",
    ["System validation (CSV)", "AI model validation", "Data pipeline quality checks"],
    "An unvalidated system or model is a Data Integrity risk regardless of how good its outputs look on the surface.",
    "Before go-live, the client's new data pipeline is validated against known test cases to confirm it transforms data correctly.",
)

term_expander(
    "Model Explainability",
    "Model explainability is the degree to which the reasoning behind an AI model's predictions can be understood by humans.",
    ["Regulatory submissions involving AI", "Scientific review of AI-driven conclusions"],
    "Without explainability, stakeholders can't assess whether a model's conclusion is driven by genuine signal or by a data quality issue.",
    "When the client's AI model flags an unusual result, explainability tools help the team see which input features drove that prediction.",
)

# ---------------------------------------------------
# Maya's Tip
# ---------------------------------------------------

st.success("""
👩‍💼 **Maya's Tip**

Whenever you encounter a new term on this engagement, ask yourself:

✔ Where does this term come from — science, engineering, or business?

✔ Could another team be using a different word for the same thing?

✔ Where would inconsistency in this term cause the most damage downstream?

These three questions are exactly what Excelra uses to decide which terms need to be
standardized before integration begins.
""")

st.divider()

# ---------------------------------------------------
# COMPLETION SCREEN
# Displayed when module4_show_completion is True.
# XP is NEVER touched here — only in the unlock button block.
# ---------------------------------------------------

if st.session_state.get("module4_show_completion", False):

    st.balloons()

    st.success("🎉 Terminology Foundation Verified!")

    st.markdown("""
    <div class="exl4-deliverable">
        <span class="exl4-ev-badge">📂 EVIDENCE ID: E-004</span>
        <h4>📖 Standardized Project Data Dictionary</h4>
        <b>Deliverable Status:</b> ✅ Verified<br><br>
        You have established a shared scientific and business vocabulary for the client
        engagement, covering Drug Discovery, Clinical Research, Data Engineering, Data
        Integrity, and AI & Digital Transformation terminology. This ensures consistent
        interpretation of Life Sciences concepts across research, data engineering,
        analytics, AI, and regulatory teams — and prepares you for the technical modules
        that follow.
    </div>
    """, unsafe_allow_html=True)

    st.success("""
✔ Mission 4 Completed

📂 Evidence Added: Standardized Project Data Dictionary

Investigation Progress: 4 / 12 Evidence Collected

⭐ +25 XP Awarded

🛰 Next Mission: Identify the stakeholders involved in the data journey and determine who interacted with each system.
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➡ Continue to Module 5", use_container_width=True, type="primary"):
            st.session_state.module4_show_completion = False
            st.switch_page("pages/05_Module_5_Stakeholders.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.session_state.module4_show_completion = False
            st.switch_page("pages/00_Dashboard.py")
    with c3:
        if st.button("🔄 Review Module", use_container_width=True):
            st.session_state.module4_show_completion = False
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
    "👩‍💼 Maya: Before I add the Standardized Project Data Dictionary to your case file, "
    "let's confirm you can apply this vocabulary — not just recall it."
)

questions = [
    {
        "key": "m4_q1",
        "prompt": "1️⃣ A client uses three different names for the same protein target across multiple systems. "
                  "Which Excelra practice helps ensure the data can still be integrated consistently?",
        "options": [
            "Increasing the number of AI models used",
            "Standardizing terminology and mapping it to a single master record",
            "Deleting the duplicate records without review",
            "Ignoring the naming differences since the data still 'looks similar'",
        ],
        "answer": "Standardizing terminology and mapping it to a single master record",
        "hint": "Think about what Excelra does when 'Compound' and 'Molecule' refer to the same entity.",
        "explanation": "Standardizing terminology and mapping every variant to a single master record ensures the same real-world entity is treated consistently across systems.",
        "why_it_matters": "This is exactly what Excelra does before integrating a client's data — it's the foundation of the terminology mission.",
    },
    {
        "key": "m4_q2",
        "prompt": "2️⃣ An investigator finds that a lab value was changed, but cannot determine who changed it, "
                  "when, or why. Which concept has most clearly failed here?",
        "options": [
            "Feature Engineering",
            "Audit Trail",
            "Data Curation",
            "Model Explainability",
        ],
        "answer": "Audit Trail",
        "hint": "Think about which concept records who changed a value, when, and why.",
        "explanation": "An audit trail is the secure history of who changed a record, what changed, when, and why. Its absence here means that history could not be reconstructed.",
        "why_it_matters": "Missing audit trails are one of the most common Data Integrity failures Excelra investigates on client engagements.",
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
    if st.button("🔓 Unlock Standardized Project Data Dictionary", use_container_width=True):

        st.toast("📂 Standardized Project Data Dictionary added to your case file.")
        st.toast("⭐ +25 XP Earned")

        # --- XP awarded ONCE, here only ---
        st.session_state.completed_modules.append(4)
        st.session_state.current_module = 5
        st.session_state.xp += 25

        if "Standardized Project Data Dictionary" not in st.session_state.collected_clues:
            st.session_state.collected_clues.append("Standardized Project Data Dictionary")

        save_progress(st.session_state["user_id"])

        st.session_state.module4_show_completion = True
        st.rerun()

elif already_completed:
    st.info("📌 You are reviewing this module. No additional XP will be awarded.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("➡ Continue to Module 5", use_container_width=True, type="primary"):
            st.switch_page("pages/05_Module_5_Stakeholders.py")
    with c2:
        if st.button("🏠 Return to Dashboard", use_container_width=True):
            st.switch_page("pages/00_Dashboard.py")