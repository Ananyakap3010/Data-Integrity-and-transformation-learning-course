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
    page_title="Final Certification Assessment",
    page_icon="🎓",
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

if "assessment_passed" not in st.session_state:
    st.session_state.assessment_passed = False

if "certificate_ready" not in st.session_state:
    st.session_state.certificate_ready = False

if "final_score" not in st.session_state:
    st.session_state.final_score = 0

# Certification-scoped state (single official attempt, namespaced)
if "cert_attempted" not in st.session_state:
    st.session_state.cert_attempted = False

if "cert_score" not in st.session_state:
    st.session_state.cert_score = 0

if "cert_percentage" not in st.session_state:
    st.session_state.cert_percentage = 0

if "cert_passed" not in st.session_state:
    st.session_state.cert_passed = False

if "cert_answers" not in st.session_state:
    st.session_state.cert_answers = {}

if "cert_xp_awarded" not in st.session_state:
    st.session_state.cert_xp_awarded = False

TOTAL_QUESTIONS = 20
PASSING_SCORE = 13  # 65%

# ---------------------------------------------------
# Shared Styles
# ---------------------------------------------------

st.markdown("""
<style>
.cert-card {
    background: rgba(255,255,255,0.55);
    backdrop-filter: blur(6px);
    border: 2px solid #f8bfd7;
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 4px 14px rgba(176,0,91,0.08);
    margin-bottom: 16px;
}
.cert-header {
    background: linear-gradient(135deg,#ffe8f2,#fff8fc);
    padding: 28px;
    border-radius: 18px;
    border: 2px solid #f8bfd7;
    margin-bottom: 20px;
}
.cert-pink-title { color:#b0005b; }

.cert-overview-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-top: 10px;
}
.cert-overview-item {
    background: rgba(255,255,255,0.6);
    border: 2px solid #f8bfd7;
    border-radius: 14px;
    padding: 14px;
    text-align: center;
}
.cert-overview-label {
    font-size: 12px;
    color: #6b0040;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.4px;
}
.cert-overview-value {
    font-size: 18px;
    color: #b0005b;
    font-weight: 800;
    margin-top: 4px;
}

.cert-category-tag {
    display: inline-block;
    background: #ffe0ec;
    color: #b0005b;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.3px;
    text-transform: uppercase;
    padding: 3px 10px;
    border-radius: 10px;
    margin-bottom: 8px;
}

.cert-score-box {
    text-align: center;
    background: linear-gradient(135deg,#fff0f6,#ffe8f2);
    border: 3px solid #f8bfd7;
    border-radius: 22px;
    padding: 30px;
}
.cert-score-value {
    font-size: 46px;
    font-weight: 900;
    color: #b0005b;
}

.cert-review-banner {
    background: #fff3cd;
    border: 2px solid #ffe08a;
    border-radius: 14px;
    padding: 14px 18px;
    color: #7a5b00;
    font-weight: 600;
    margin-bottom: 18px;
}

.cert-fail-topic {
    background: rgba(255,255,255,0.6);
    border: 2px solid #f8bfd7;
    border-radius: 12px;
    padding: 10px 16px;
    font-weight: 700;
    color: #b0005b;
    margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Question Bank (scenario-based, all previous modules)
# ---------------------------------------------------

QUESTIONS = [
    {
        "id": "q1", "category": "Business Understanding",
        "prompt": "A client's leadership team wants to jump straight into buying AI software before Excelra has assessed their business processes. What should Excelra recommend first?",
        "options": [
            "Proceed with the AI purchase to save time",
            "First understand the client's business goals, processes, and stakeholders",
            "Ask the client to reduce their workforce",
            "Recommend a different vendor"
        ],
        "answer": "First understand the client's business goals, processes, and stakeholders"
    },
    {
        "id": "q2", "category": "Business Understanding",
        "prompt": "Why does Excelra begin every engagement with a Business Understanding phase rather than a technical audit?",
        "options": [
            "Technical audits are more expensive",
            "Recommendations must be grounded in the client's actual business objectives",
            "Clients prefer longer engagements",
            "It is required by law"
        ],
        "answer": "Recommendations must be grounded in the client's actual business objectives"
    },
    {
        "id": "q3", "category": "Data Journey",
        "prompt": "A lab result is generated by an instrument, then manually copied into a paper record. At which point does Data Integrity risk first increase?",
        "options": [
            "When the instrument generates the result",
            "When the value is manually transcribed",
            "When the record is archived",
            "When the patient receives treatment"
        ],
        "answer": "When the value is manually transcribed"
    },
    {
        "id": "q4", "category": "Data Journey",
        "prompt": "Which sequence best reflects how a single data point should remain trustworthy from generation to its effect on a patient?",
        "options": [
            "Generate → Approve → Capture → Analyze",
            "Generate → Capture → Review → Approve → Archive → Analyze → Patient Safety",
            "Capture → Generate → Patient Safety → Review",
            "Archive → Generate → Capture → Approve"
        ],
        "answer": "Generate → Capture → Review → Approve → Archive → Analyze → Patient Safety"
    },
    {
        "id": "q5", "category": "Terminology",
        "prompt": "A regulator asks who modified a regulated dataset before submission, but the system cannot answer. Which Data Integrity principle has been compromised?",
        "options": [
            "Attributability",
            "Legibility",
            "Availability",
            "Portability"
        ],
        "answer": "Attributability"
    },
    {
        "id": "q6", "category": "Terminology",
        "prompt": "A dataset exists, but no one can explain how or when a specific value was captured. Which ALCOA+ principle is most directly at risk?",
        "options": [
            "Contemporaneous",
            "Confidential",
            "Compressed",
            "Convertible"
        ],
        "answer": "Contemporaneous"
    },
    {
        "id": "q7", "category": "Stakeholders",
        "prompt": "A discrepancy is found in a laboratory record just before product release. Who is responsible for independently reviewing that record before it can be approved?",
        "options": [
            "Procurement",
            "Quality Assurance",
            "Marketing",
            "IT Helpdesk"
        ],
        "answer": "Quality Assurance"
    },
    {
        "id": "q8", "category": "Stakeholders",
        "prompt": "An AI model produces a flawed recommendation. Who remains accountable for the resulting scientific and regulatory decision?",
        "options": [
            "The AI model itself",
            "Qualified personnel who reviewed and approved the outcome",
            "No one, since AI made the decision",
            "The software vendor exclusively"
        ],
        "answer": "Qualified personnel who reviewed and approved the outcome"
    },
    {
        "id": "q9", "category": "Enterprise Systems",
        "prompt": "A client stores structured sample data in one system and unstructured lab notes in another, with no link between them. What risk does this create?",
        "options": [
            "Faster reporting",
            "Difficulty tracing a single data point across systems",
            "Lower storage costs",
            "Improved data consistency automatically"
        ],
        "answer": "Difficulty tracing a single data point across systems"
    },
    {
        "id": "q10", "category": "Enterprise Systems",
        "prompt": "Which system is designed specifically to manage laboratory samples, workflows, and test results?",
        "options": [
            "ERP",
            "CRM",
            "LIMS",
            "Payroll System"
        ],
        "answer": "LIMS"
    },
    {
        "id": "q11", "category": "Compliance",
        "prompt": "A client's electronic records and signatures need to meet U.S. regulatory expectations for authenticity and integrity. Which regulation applies?",
        "options": [
            "ISO 9001",
            "21 CFR Part 11",
            "GDPR",
            "ICH Q9"
        ],
        "answer": "21 CFR Part 11"
    },
    {
        "id": "q12", "category": "Compliance",
        "prompt": "A client asks why GMP matters if their products already pass final testing. What is the best explanation?",
        "options": [
            "GMP is optional once testing passes",
            "GMP ensures consistent, controlled production, not just a final check",
            "GMP only applies to marketing materials",
            "GMP replaces the need for testing"
        ],
        "answer": "GMP ensures consistent, controlled production, not just a final check"
    },
    {
        "id": "q13", "category": "Digital Transformation",
        "prompt": "A client wants to reduce manual transcription errors between systems. Which capability should Excelra recommend?",
        "options": [
            "Automated, validated data pipelines between systems",
            "Hiring more staff to transcribe manually",
            "Removing the audit trail to simplify records",
            "Switching to paper-only records"
        ],
        "answer": "Automated, validated data pipelines between systems"
    },
    {
        "id": "q14", "category": "Digital Transformation",
        "prompt": "Why does Excelra emphasize that automation 'empowers' rather than 'replaces' laboratory personnel?",
        "options": [
            "Automation cannot be trusted",
            "Personnel remain accountable for scientific and regulatory judgment",
            "Automation is only cosmetic",
            "Regulators forbid full automation"
        ],
        "answer": "Personnel remain accountable for scientific and regulatory judgment"
    },
    {
        "id": "q15", "category": "Data Quality",
        "prompt": "A client's dataset contains the same molecule record duplicated across three systems. Which Data Quality dimension is most directly violated?",
        "options": [
            "Timeliness",
            "Uniqueness",
            "Portability",
            "Legibility"
        ],
        "answer": "Uniqueness"
    },
    {
        "id": "q16", "category": "Data Quality",
        "prompt": "An AI model begins linking compounds to the wrong biological targets. Investigation shows the underlying metadata was incomplete and inconsistent. What is the most accurate conclusion?",
        "options": [
            "The AI algorithm is fundamentally broken",
            "The AI learned patterns from inconsistent underlying data",
            "The AI needs more computing power",
            "The issue is unrelated to data quality"
        ],
        "answer": "The AI learned patterns from inconsistent underlying data"
    },
    {
        "id": "q17", "category": "AI Readiness",
        "prompt": "A client wants to deploy an AI model trained on incomplete, ungoverned data. What should Excelra recommend before deployment?",
        "options": [
            "Deploy now and fix data issues later",
            "Assess and improve data quality and governance before deployment",
            "Increase the model's training speed",
            "Skip AI and rely only on manual review forever"
        ],
        "answer": "Assess and improve data quality and governance before deployment"
    },
    {
        "id": "q18", "category": "AI Readiness",
        "prompt": "Why does Excelra insist on Explainable AI even when a model performs well statistically?",
        "options": [
            "Explainability makes models run faster",
            "Regulators and scientists must be able to trace a decision back to its evidence",
            "Explainability is only a marketing feature",
            "It has no real business impact"
        ],
        "answer": "Regulators and scientists must be able to trace a decision back to its evidence"
    },
    {
        "id": "q19", "category": "Root Cause Analysis",
        "prompt": "A client shows duplicate records, inconsistent terminology, and manual data transfers. These findings, taken together, most likely point to which root cause?",
        "options": [
            "A one-off, isolated data entry mistake",
            "A lack of clearly assigned data governance and ownership",
            "An unavoidable limitation of all laboratory software",
            "A cybersecurity breach"
        ],
        "answer": "A lack of clearly assigned data governance and ownership"
    },
    {
        "id": "q20", "category": "Recommendations",
        "prompt": "Given governance, terminology, validation, and audit trail issues, which sequence reflects Excelra's recommended order of recommendations?",
        "options": [
            "Improve AI readiness, then fix governance last",
            "Standardize terminology, then improve governance, then automate validation, then strengthen audit trails",
            "Improve governance, then standardize terminology, then automate validation, then strengthen audit trails",
            "Strengthen audit trails only, since it satisfies regulators immediately"
        ],
        "answer": "Improve governance, then standardize terminology, then automate validation, then strengthen audit trails"
    },
]

CATEGORY_ORDER = []
for q in QUESTIONS:
    if q["category"] not in CATEGORY_ORDER:
        CATEGORY_ORDER.append(q["category"])

# ---------------------------------------------------
# Header
# ---------------------------------------------------

st.markdown("""
<div class="cert-header">
<h2 class="cert-pink-title">🎓 Excelra Final Certification Assessment</h2>
Congratulations on completing the complete Excelra consulting engagement. Throughout this journey
you've explored business processes, enterprise systems, compliance, data quality, digital
transformation, AI readiness, and root cause analysis.
<br><br>
This final assessment evaluates whether you're ready to apply these concepts in a real client
engagement.
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="cert-overview-grid">
    <div class="cert-overview-item">
        <div class="cert-overview-label">Questions</div>
        <div class="cert-overview-value">{TOTAL_QUESTIONS}</div>
    </div>
    <div class="cert-overview-item">
        <div class="cert-overview-label">Passing Score</div>
        <div class="cert-overview-value">65%</div>
    </div>
    <div class="cert-overview-item">
        <div class="cert-overview-label">Time</div>
        <div class="cert-overview-value">No Limit</div>
    </div>
    <div class="cert-overview-item">
        <div class="cert-overview-label">Attempts</div>
        <div class="cert-overview-value">One Official Attempt</div>
    </div>
    <div class="cert-overview-item">
        <div class="cert-overview-label">Difficulty</div>
        <div class="cert-overview-value">Intermediate</div>
    </div>
    <div class="cert-overview-item">
        <div class="cert-overview-label">Certificate</div>
        <div class="cert-overview-value">Unlocked on Pass</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")

all_modules_done = all(m in st.session_state.completed_modules for m in range(1, 13))

if not all_modules_done and not st.session_state.cert_attempted:
    st.warning("⚠️ You have not yet completed all 12 learning modules. You may still take this "
               "assessment, but the certificate can only unlock once every module is complete.")

# ---------------------------------------------------
# REVIEW MODE (already attempted)
# ---------------------------------------------------

if st.session_state.cert_attempted:

    st.markdown(
        '<div class="cert-review-banner">🔁 You have already completed the Final Certification '
        'Assessment. This was your one official attempt — you are now reviewing your results.</div>',
        unsafe_allow_html=True
    )

    score = st.session_state.cert_score
    percentage = st.session_state.cert_percentage
    passed = st.session_state.cert_passed

    st.markdown(f"""
    <div class="cert-score-box">
        <div class="cert-overview-label">Final Score</div>
        <div class="cert-score-value">{percentage}%</div>
        <div style="font-weight:600;color:#6b0040;">{score} / {TOTAL_QUESTIONS} correct</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if passed:
        st.success("""
### 🎉 Congratulations!

You have successfully demonstrated your understanding of Excelra's Data Integrity & Digital
Transformation methodology.
""")

        cert_ready = passed 

        if cert_ready:
            st.info("📜 **Certificate Status:** Unlocked")

        nav_cols = st.columns(2)
        with nav_cols[0]:
            if st.button("🏠 Dashboard", use_container_width=True, key="cert_dash_review"):
                st.switch_page("pages/00_Dashboard.py")
        with nav_cols[1]:
            if st.button("🎓 Excelra Learning Academy", use_container_width=True, key="cert_academy_review"):
                st.switch_page("pages/00_Dashboard.py")
    else:
        st.error("""
### Unfortunately, you did not meet the qualifying score.

Please review the learning modules and return when you're ready.
""")

        wrong_categories = sorted(set(
            q["category"] for q in QUESTIONS
            if st.session_state.cert_answers.get(q["id"]) != q["answer"]
        ))

        if wrong_categories:
            st.markdown("**Topics needing improvement:**")
            for cat in wrong_categories:
                st.markdown(f'<div class="cert-fail-topic">📖 {cat}</div>', unsafe_allow_html=True)

        nav_cols = st.columns(2)
        with nav_cols[0]:
            if st.button("🔄 Retake Assessment", use_container_width=True, key="cert_retake"):
                st.session_state.cert_attempted = False
                st.session_state.cert_score = 0
                st.session_state.cert_answers = {}
                for q in QUESTIONS:
                    if f"cert_radio_{q['id']}" in st.session_state:
                        del st.session_state[f"cert_radio_{q['id']}"]
                st.rerun()
        with nav_cols[1]:
            if st.button("🏠 Dashboard", use_container_width=True, key="cert_dash_fail"):
                st.switch_page("pages/00_Dashboard.py")

    st.divider()
    st.subheader("📋 Review Your Assessment")
    st.caption("Correct answers and explanations are now available for review.")

    for q in QUESTIONS:
        user_answer = st.session_state.cert_answers.get(q["id"])
        was_correct = user_answer == q["answer"]

        with st.container(border=True):
            st.markdown(f'<span class="cert-category-tag">{q["category"]}</span>', unsafe_allow_html=True)
            st.markdown(f"**{q['prompt']}**")
            if was_correct:
                st.success(f"✅ Your answer: {user_answer}")
            else:
                st.error(f"❌ Your answer: {user_answer or 'No answer recorded'}")
                st.info(f"Correct answer: {q['answer']}")
                
    # VIEW CERTIFICATE BUTTON MOVED TO THE BOTTOM
    if passed:
        st.divider()
        if st.button("📜 View Certificate", use_container_width=True, type="primary", key="cert_view_bottom"):
            st.switch_page("pages/14_Certificate.py")

    st.stop()

# ---------------------------------------------------
# ASSESSMENT MODE (single official attempt)
# ---------------------------------------------------

st.info("""
👩‍🔬 **Maya**

This final assessment evaluates whether you're ready to apply Excelra's methodology in a real client
engagement. Answer thoughtfully — **this is your one official attempt**, and answers are not revealed
until you submit the full assessment.
""")

answered_count = sum(
    1 for q in QUESTIONS if st.session_state.get(f"cert_radio_{q['id']}") is not None
)
st.progress(answered_count / TOTAL_QUESTIONS)
st.caption(f"Question progress: {answered_count} / {TOTAL_QUESTIONS} answered")

st.divider()

current_category = None
for q in QUESTIONS:
    if q["category"] != current_category:
        current_category = q["category"]
        st.markdown(f"### 🗂 {current_category}")

    with st.container(border=True):
        st.markdown(f'<span class="cert-category-tag">{q["category"]}</span>', unsafe_allow_html=True)
        st.markdown(f"**{q['prompt']}**")
        st.radio(
            " ",
            q["options"],
            index=None,
            key=f"cert_radio_{q['id']}",
            label_visibility="collapsed"
        )

st.divider()

if st.button("⚖️ Submit Final Certification Assessment", use_container_width=True, type="primary"):

    responses = {q["id"]: st.session_state.get(f"cert_radio_{q['id']}") for q in QUESTIONS}

    if any(v is None for v in responses.values()):
        st.warning("⚠️ Please answer every question before submitting your final assessment.")
        st.stop()

    score = sum(1 for q in QUESTIONS if responses[q["id"]] == q["answer"])
    percentage = round((score / TOTAL_QUESTIONS) * 100)
    passed = score >= PASSING_SCORE

    st.session_state.cert_answers = responses
    st.session_state.cert_score = score
    st.session_state.cert_percentage = percentage
    st.session_state.cert_passed = passed
    st.session_state.cert_attempted = True

    if not st.session_state.cert_xp_awarded:
        st.session_state.xp += 100
        st.session_state.cert_xp_awarded = True

    # Keep every file synchronized (only unlock certificate if actually passed)
    if passed:
        st.session_state.assessment_passed = True
        st.session_state.certificate_ready = True
        st.session_state.certificate_unlocked = True
    else:
        st.session_state.assessment_passed = False
        st.session_state.certificate_ready = False
        st.session_state.certificate_unlocked = False

    # Save score for certificate page
    st.session_state.final_score = score


    if "user_id" in st.session_state:
        save_progress(st.session_state["user_id"])

    st.rerun()