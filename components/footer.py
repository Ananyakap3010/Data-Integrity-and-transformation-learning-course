# components/footer.py
import streamlit as st

def render_system_footer():
    """Renders a non-intrusive compliance platform attribution layout at the root container base."""
    footer_html = """
    <div style="
        margin-top: 60px; margin-bottom: 20px; text-align: center; 
        border-top: 1px solid #F3D8E6; padding-top: 16px;
    ">
        <span style="font-family: 'Poppins', sans-serif; font-size: 12px; font-weight: 600; color: #2D2D2D;">
            Excelra <span style="color: #FF4FA3;">AI Learning System</span>
        </div>
        <div style="font-size: 11px; color: #6B7280; margin-top: 2px; font-family: 'Inter', sans-serif;">
            Secure Sandbox Environment v1.0.0 // Regulatory Data Strategy & Integrity Core
        </div>
    </div>
    """
    st.markdown(footer_html, unsafe_allow_html=True)