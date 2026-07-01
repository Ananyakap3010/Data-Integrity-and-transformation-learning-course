# components/hero.py
import streamlit as st

def render_module_hero(title: str, objective: str, chapter_tag: str, bg_gradient: str = "linear-gradient(135deg, rgba(255, 79, 163, 0.04) 0%, rgba(124, 77, 255, 0.04) 100%)"):
    """Generates a contextual title banner element at the head of content chapters."""
    
    hero_html = f"""
    <div style="
        background: {bg_gradient};
        border: 1px solid #F3D8E6;
        border-radius: 16px;
        padding: 32px;
        margin-bottom: 24px;
    ">
        <span class="notebook-sticker sticker-clue">{chapter_tag}</span>
        <h2 style="margin: 6px 0 8px 0; font-family: 'Poppins', sans-serif; font-size: 28px; color: #2D2D2D; letter-spacing: -0.5px;">
            {title}
        </h2>
        <p style="margin: 0; font-family: 'Inter', sans-serif; font-size: 14px; color: #6B7280; max-width: 700px; line-height: 1.5;">
            <strong>Active Sector Directive:</strong> {objective}
        </p>
    </div>
    """
    st.markdown(hero_html, unsafe_allow_html=True)