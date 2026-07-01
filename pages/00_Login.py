import streamlit as st
import sys
import os
from components.sidebar import show_sidebar

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Excelra Investigation Portal",
    page_icon="🧬",
    layout="wide"
)

# Ensure project root is on sys.path
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from utils.session import init_session_state
from utils.storage import (
    initialize_database,
    register_user,
    login_user,
    load_progress,
)
from utils.theme import load_theme

initialize_database()
load_theme()
init_session_state()

# Already logged in
if st.session_state.get("authenticated", False):
    show_sidebar()
    st.switch_page("pages/00_Dashboard.py")

# --------------------------------------------------
# PAGE-LOCAL STYLING (additive only)
# --------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap');

    :root {
        --nc-rose: #EC407A;
        --nc-plum: #7B1FA2;
        --nc-ink: #2A1730;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Hide default Streamlit chrome padding */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 1.5rem !important;
        max-width: 100% !important;
    }
    
    /* Ensure columns start perfectly aligned from the top */
    [data-testid="stColumn"] {
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
    }

    /* ---------------- Floating ambient shapes ---------------- */
    .nc-float {
        position: fixed;
        border-radius: 50%;
        filter: blur(60px);
        opacity: 0.35;
        z-index: 0;
        pointer-events: none;
        animation: nc-drift 14s ease-in-out infinite;
    }
    .nc-float.f1 { width: 260px; height: 260px; top: 6%; left: 3%;
        background: radial-gradient(circle, var(--nc-rose), transparent 70%); }
    .nc-float.f2 { width: 320px; height: 320px; bottom: 4%; left: 18%;
        background: radial-gradient(circle, var(--nc-plum), transparent 70%);
        animation-delay: 3s; }
    .nc-float.f3 { width: 220px; height: 220px; top: 40%; right: 6%;
        background: radial-gradient(circle, var(--nc-rose), transparent 70%);
        animation-delay: 6s; }

    @keyframes nc-drift {
        0%, 100% { transform: translate(0, 0) scale(1); }
        50% { transform: translate(18px, -22px) scale(1.06); }
    }

    /* ---------------- LEFT: Login Form Styled as a Glass Card ---------------- */
    
    /* We apply the glass card styles DIRECTLY to the Streamlit form */
    [data-testid="stForm"] {
        background: linear-gradient(160deg, rgba(255,255,255,0.72), rgba(255,255,255,0.42)) !important;
        backdrop-filter: blur(18px) !important;
        -webkit-backdrop-filter: blur(18px) !important;
        border: 1px solid rgba(236, 64, 122, 0.22) !important;
        border-radius: 20px !important;
        padding: 2.1rem 2rem 1.6rem 2rem !important;
        box-shadow: 0 20px 45px -20px rgba(123, 31, 162, 0.35), 0 2px 8px rgba(236,64,122,0.10) !important;
        animation: nc-rise 0.6s cubic-bezier(0.22, 1, 0.36, 1);
        transition: box-shadow 0.35s ease, transform 0.35s ease;
        margin-bottom: 1rem;
    }
    
    [data-testid="stForm"]:hover {
        box-shadow: 0 26px 55px -18px rgba(123, 31, 162, 0.42), 0 4px 12px rgba(236,64,122,0.14) !important;
    }

    @keyframes nc-rise {
        from { opacity: 0; transform: translateY(14px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .nc-logo-row {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.55rem;
        margin-bottom: 0.4rem;
    }
    .nc-logo-badge {
        width: 44px; height: 44px;
        border-radius: 13px;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.35rem;
        background: linear-gradient(135deg, var(--nc-rose), var(--nc-plum));
        box-shadow: 0 6px 16px -4px rgba(236,64,122,0.55);
    }
    .nc-logo-word {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 1.35rem;
        letter-spacing: -0.01em;
        background: linear-gradient(135deg, var(--nc-plum), var(--nc-rose));
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }

    .nc-login-heading {
        text-align: center;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 1.55rem;
        color: var(--nc-ink);
        margin: 0.6rem 0 0.15rem 0;
    }
    .nc-login-sub {
        text-align: center;
        font-size: 0.88rem;
        color: #6b5a72;
        margin-bottom: 1.4rem;
    }

    .stTextInput input {
        border-radius: 12px !important;
        border: 1px solid rgba(123, 31, 162, 0.18) !important;
        background: rgba(255,255,255,0.65) !important;
        transition: border-color 0.25s ease, box-shadow 0.25s ease;
    }
    .stTextInput input:focus {
        border-color: var(--nc-rose) !important;
        box-shadow: 0 0 0 3px rgba(236,64,122,0.14) !important;
    }
    .stTextInput label {
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        color: var(--nc-ink) !important;
    }

    .stFormSubmitButton button {
        border-radius: 12px !important;
        border: none !important;
        background: linear-gradient(135deg, var(--nc-rose), var(--nc-plum)) !important;
        color: white !important;
        font-weight: 600 !important;
        padding: 0.65rem 0 !important;
        margin-top: 0.4rem;
        box-shadow: 0 10px 22px -8px rgba(236,64,122,0.55);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .stFormSubmitButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 14px 26px -8px rgba(236,64,122,0.65);
    }

    .nc-login-footer {
        text-align: center;
        font-size: 0.75rem;
        color: #9a8aa0;
        margin-top: 1.1rem;
        letter-spacing: 0.01em;
    }

    /* ---------------- RIGHT: Dashboard-style panel ---------------- */
    .nc-hero-panel {
        position: relative;
        overflow: hidden;
        border-radius: 20px;
        padding: 2.1rem 2.2rem;
        background:
            radial-gradient(circle at 85% 15%, rgba(255,255,255,0.18), transparent 55%),
            linear-gradient(135deg, #7B1FA2 0%, #AD1457 55%, #EC407A 100%);
        box-shadow: 0 24px 50px -18px rgba(123, 31, 162, 0.5);
        color: white;
        margin-bottom: 1rem;
        animation: nc-rise 0.6s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .nc-hero-panel::before {
        content: "";
        position: absolute;
        inset: 0;
        background-image:
            radial-gradient(circle, rgba(255,255,255,0.5) 1px, transparent 1.6px);
        background-size: 26px 26px;
        opacity: 0.10;
    }
    .nc-hero-panel::after {
        content: "🧬";
        position: absolute;
        font-size: 11rem;
        right: -1.5rem;
        top: -2.2rem;
        opacity: 0.14;
        transform: rotate(12deg);
    }
    .nc-hero-eyebrow {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        background: rgba(255,255,255,0.18);
        border: 1px solid rgba(255,255,255,0.3);
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        margin-bottom: 0.8rem;
        position: relative;
    }
    .nc-hero-panel h1 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.1rem;
        font-weight: 700;
        margin: 0 0 0.15rem 0;
        color: white !important;
        position: relative;
    }
    .nc-hero-panel h3 {
        font-weight: 500;
        font-size: 1.05rem;
        opacity: 0.92;
        margin: 0 0 0.7rem 0;
        color: white !important;
        position: relative;
    }
    .nc-hero-panel p {
        font-size: 0.92rem;
        opacity: 0.88;
        max-width: 34rem;
        margin: 0;
        color: white !important;
        position: relative;
    }

    .nc-info-card {
        border-radius: 20px;
        padding: 1.25rem 1.35rem;
        background: rgba(255,255,255,0.65);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(236, 64, 122, 0.16);
        box-shadow: 0 10px 24px -14px rgba(123, 31, 162, 0.28);
        min-height: 105px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    }
    .nc-info-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 16px 30px -14px rgba(123, 31, 162, 0.38);
        border-color: rgba(236, 64, 122, 0.35);
    }
    .nc-info-card h4 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.98rem;
        font-weight: 600;
        color: var(--nc-ink);
        margin: 0 0 0.3rem 0;
    }
    .nc-info-card p {
        font-size: 0.82rem;
        color: #6b5a72;
        margin: 0;
        line-height: 1.4;
    }

    .nc-stat-card {
        text-align: center;
        border-radius: 20px;
        padding: 1rem 0.5rem;
        background: rgba(255,255,255,0.65);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(123, 31, 162, 0.16);
        box-shadow: 0 8px 18px -12px rgba(123, 31, 162, 0.3);
        transition: transform 0.25s ease;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 90px;
    }
    .nc-stat-card:hover { transform: translateY(-2px); }
    .nc-stat-card .icon { font-size: 1.4rem; margin-bottom: 0.2rem; }
    .nc-stat-card .val {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.95rem;
        font-weight: 700;
        color: var(--nc-ink);
    }
    .nc-stat-card .lab {
        font-size: 0.68rem;
        color: #8a7891;
        margin-top: 0.1rem;
    }

    .nc-section-label {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #9a5f8c;
        margin: 1.2rem 0 0.6rem 0.1rem;
    }

    @media (max-width: 900px) {
        .nc-hero-panel::after { display: none; }
    }
    </style>

    <div class="nc-float f1"></div>
    <div class="nc-float f2"></div>
    <div class="nc-float f3"></div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# SPLIT SCREEN LAYOUT
# --------------------------------------------------

left, right = st.columns([0.45, 0.55], gap="large")

# ==================================================
# LEFT SIDE — LOGIN EXPERIENCE
# ==================================================

with left:
    # We put the logo and text INSIDE the form so they share the same CSS container box
    with st.form("login_form", clear_on_submit=False):
        
        st.markdown(
            """
            <div class="nc-logo-row">
                <div class="nc-logo-badge">🧬</div>
                <div class="nc-logo-word">Excelra</div>
            </div>
            <div class="nc-login-heading">Welcome, Investigator</div>
            <div class="nc-login-sub">Sign in to continue Case NC-014</div>
            """,
            unsafe_allow_html=True,
        )

        investigator_name = st.text_input(
            "👤 Investigator Name",
            placeholder="Enter your full name"
        )

        investigator_email = st.text_input(
            "📧 Email Address",
            placeholder="Enter your email address"
        )

        investigator_password = st.text_input(
            "🔒 Password",
            type="password",
            placeholder="Create or enter password"
        )

        organization = st.text_input(
            "🏢 Organization",
            value="Excelra"
        )

        submitted = st.form_submit_button(
            "🚀 Start Investigation",
            use_container_width=True
        )
        
        st.markdown(
            '<div class="nc-login-footer">Secure Login • Excelra Learning Repository</div>',
            unsafe_allow_html=True,
        )

# ==================================================
# RIGHT SIDE — DASHBOARD-STYLE INFO PANEL
# ==================================================

with right:
    # Hero card
    st.markdown(
        """
        <div class="nc-hero-panel">
            <span class="nc-hero-eyebrow">Case NC-014</span>
            <h1>🧬 Excelra</h1>
            <h3>Data Integrity Investigation Portal</h3>
            <p>Protecting trustworthy records, product quality, and patient safety —
            one piece of evidence at a time.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Info cards section
    st.markdown('<div class="nc-section-label">What You\'ll Investigate</div>', unsafe_allow_html=True)

    row1c1, row1c2 = st.columns(2, gap="medium")
    with row1c1:
        st.markdown(
            """
            <div class="nc-info-card">
                <h4>🧪 Laboratory Systems</h4>
                <p>Trace how data moves through QC instruments, LIMS, and lab records.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with row1c2:
        st.markdown(
            """
            <div class="nc-info-card">
                <h4>📋 Regulatory Compliance</h4>
                <p>Apply ALCOA+, GxP, and 21 CFR Part 11 principles to real findings.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div style="margin-top: 1rem;"></div>', unsafe_allow_html=True)

    row2c1, row2c2 = st.columns(2, gap="medium")
    with row2c1:
        st.markdown(
            """
            <div class="nc-info-card">
                <h4>🤖 AI &amp; Digital Transformation</h4>
                <p>Understand how AI depends on trustworthy, well-governed data.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with row2c2:
        st.markdown(
            """
            <div class="nc-info-card">
                <h4>🎯 Root Cause Analysis</h4>
                <p>Move past symptoms to identify the true root cause of Case NC-014.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Statistics row section
    st.markdown('<div class="nc-section-label">Investigation at a Glance</div>', unsafe_allow_html=True)

    stat_cols = st.columns(4, gap="small")
    stats = [
        ("🧩", "Missions", "Multiple"),
        ("🗂️", "Evidence", "Collected"),
        ("⏱️", "Duration", "45–60 min"),
        ("📜", "Outcome", "Case Report"),
    ]
    for col, (icon, label, val) in zip(stat_cols, stats):
        with col:
            st.markdown(
                f"""
                <div class="nc-stat-card">
                    <div class="icon">{icon}</div>
                    <div class="val">{val}</div>
                    <div class="lab">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --------------------------------------------------
# LOGIN / REGISTER LOGIC (unchanged)
# --------------------------------------------------

if submitted:
    if investigator_name.strip() == "":
        st.error("Please enter your name.")
        st.stop()

    if investigator_email.strip() == "":
        st.error("Please enter your email address.")
        st.stop()

    if "@" not in investigator_email:
        st.error("❌ Please enter a valid email address (must contain '@').")
        st.stop()

    if investigator_password.strip() == "":
        st.error("Please enter a password.")
        st.stop()

    # Attempt Login
    user_id, status = login_user(
        investigator_email,
        investigator_password
    )

    # EXISTING USER
    if status == "SUCCESS":
        st.session_state["authenticated"] = True
        st.session_state["user_id"] = user_id
        st.session_state["learner_name"] = investigator_name
        st.session_state["organization"] = organization

        load_progress(user_id)
        st.success("👋 Welcome back, Investigator!")
        st.switch_page("pages/00_Dashboard.py")

    # WRONG PASSWORD
    elif status == "WRONG_PASSWORD":
        st.error("❌ Incorrect password. Please try again.")

    # EMAIL NOT FOUND → REGISTER
    elif status == "EMAIL_NOT_FOUND":
        created, result = register_user(
            investigator_name,
            investigator_email,
            investigator_password,
            organization
        )

        if created:
            user_id, _ = login_user(
                investigator_email,
                investigator_password
            )

            st.session_state["authenticated"] = True
            st.session_state["user_id"] = user_id
            st.session_state["learner_name"] = investigator_name
            st.session_state["organization"] = organization

            load_progress(user_id)
            st.success("🎉 Investigator Profile Created!")
            st.switch_page("pages/00_Dashboard.py")
        else:
            st.error("❌ An account with this email already exists.")