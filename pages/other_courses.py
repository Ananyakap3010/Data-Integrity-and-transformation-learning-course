import streamlit as st
from utils.auth import require_authentication
from utils.theme import load_theme
from components.sidebar import show_sidebar

st.set_page_config(
    page_title="Excelra Learning Academy",
    page_icon="🎓",
    layout="wide"
)

require_authentication()
show_sidebar()
load_theme()

st.markdown("""
<div style="
background:linear-gradient(135deg,#ffe8f2,#fff8fc);
padding:35px;
border-radius:22px;
border:2px solid #f4bfd7;
margin-bottom:25px;
">

<h1 style="color:#b0005b;margin-bottom:5px;">
🎓 Excelra Learning Academy
</h1>

<p style="font-size:18px;color:#5d2340;">
Build domain expertise across Life Sciences, Clinical Research,
Regulatory Compliance, Data Engineering, AI and Digital Transformation.
</p>

<p style="color:#7a4d63;">
Advance your career through immersive, industry-aligned learning experiences
designed to prepare you for real-world pharmaceutical and healthcare data challenges.
</p>

</div>
""", unsafe_allow_html=True)

# ==========================================================
# CURRENT COURSE
# ==========================================================

st.markdown("## 🌟 Currently Available")

st.markdown("""
<div style="
background:white;
padding:28px;
border-radius:20px;
border:2px solid #f1bfd3;
box-shadow:0 8px 18px rgba(0,0,0,.08);
">

<h3 style="color:#b0005b;">
🤖 Data Integrity & Digital Transformation
<span style="
background:#d4f8dd;
padding:6px 12px;
border-radius:20px;
font-size:13px;
color:#0d7c32;
margin-left:10px;">
Available Now
</span>
</h3>

<p style="color:#555;">
Master Excelra's approach to Data Integrity, enterprise data management,
digital transformation, AI-ready data ecosystems, governance,
regulatory compliance and business value creation.
</p>

<b>Key Topics</b>

<ul>
<li>✔ Data Integrity</li>
<li>✔ Digital Transformation</li>
<li>✔ Enterprise Data Landscape</li>
<li>✔ Data Quality</li>
<li>✔ Compliance</li>
<li>✔ AI Readiness</li>
</ul>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

st.markdown("## 🚀 Coming Soon")

courses = [
    (
        "🧬",
        "Drug Discovery",
        "Discover how modern medicines are identified using molecular biology, computational chemistry and AI."
    ),
    (
        "💊",
        "Drug Development Lifecycle",
        "Understand how promising drug candidates progress from research to regulatory approval."
    ),
    (
        "🧪",
        "Clinical Trials",
        "Learn how clinical studies are designed, monitored and managed to ensure patient safety."
    ),
    (
        "📊",
        "Clinical Data Management",
        "Explore how clinical data is collected, validated, standardized and prepared for regulatory submissions."
    ),
    (
        "🛡️",
        "Pharmacovigilance",
        "Understand adverse event reporting, signal detection and medicine safety monitoring."
    ),
    (
        "🏥",
        "Healthcare Data Standards",
        "Master global standards including CDISC, HL7, FHIR, MedDRA and healthcare interoperability."
    )
]

cols = st.columns(3)

for i, course in enumerate(courses):

    icon, title, desc = course

    with cols[i % 3]:

        st.markdown(f"""
        <div style="
        background:white;
        padding:22px;
        border-radius:18px;
        border:1px solid #f3bfd4;
        min-height:270px;
        box-shadow:0 6px 16px rgba(0,0,0,.06);
        margin-bottom:20px;
        transition:.3s;
        ">

        <div style="font-size:42px;text-align:center;">
        {icon}
        </div>

        <h4 style="color:#b0005b;text-align:center;">
        {title}
        </h4>

        <p style="
        text-align:center;
        color:#555;
        min-height:90px;">
        {desc}
        </p>

        <div style="text-align:center;margin-top:15px;">

        <span style="
        background:#fff4d6;
        color:#b47d00;
        padding:8px 15px;
        border-radius:20px;
        font-size:13px;
        font-weight:bold;
        ">
        🚧 Coming Soon
        </span>

        </div>

        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

st.markdown("""
<div style="
background:linear-gradient(135deg,#fff8fc,#ffeef6);
padding:25px;
border-radius:18px;
border:1px solid #f3bfd4;
">

<h3 style="color:#b0005b;">
🎯 Excelra Learning Roadmap
</h3>

<div style="font-size:17px;line-height:2;color:#5d2340;">

🧬 Drug Discovery

⬇

💊 Drug Development Lifecycle

⬇

🧪 Clinical Trials

⬇

📊 Clinical Data Management

⬇

🛡️ Pharmacovigilance

⬇

🏥 Healthcare Data Standards

⬇

🤖 <b>Data Integrity & Digital Transformation</b>

</div>

</div>
""", unsafe_allow_html=True)

st.info(
    "✨ More domain-specific learning experiences are currently under development. "
    "Our goal is to build a complete learning ecosystem covering the entire pharmaceutical value chain—from drug discovery and clinical research to regulatory compliance, AI, and digital transformation."
)