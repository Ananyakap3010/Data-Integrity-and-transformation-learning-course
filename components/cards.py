# components/cards.py
import streamlit as st

def render_glass_card(title: str, content: str, variant: str = "default", footer_text: str = ""):
    """Renders a structural glassmorphic container with custom accent indicators."""
    border_color = "rgba(255, 79, 163, 0.3)"
    left_accent = "transparent"
    
    if variant == "success":
        border_color = "#22C55E"
        left_accent = "#22C55E"
    elif variant == "warning":
        border_color = "#FBBF24"
        left_accent = "#FBBF24"
    elif variant == "danger":
        border_color = "#EF4444"
        left_accent = "#EF4444"
    elif variant == "purple":
        border_color = "#7C4DFF"
        left_accent = "#7C4DFF"

    card_html = f"""
    <div class="glass-card" style="
        background: rgba(255, 255, 255, 0.8);
        border: 1px solid {border_color};
        border-left: { '4px solid ' + left_accent if left_accent != 'transparent' else '1px solid ' + border_color };
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    ">
        <h4 style="margin-top: 0; color: #2D2D2D; font-family: 'Poppins', sans-serif;">{title}</h4>
        <div style="font-family: 'Inter', sans-serif; font-size: 14px; color: #2D2D2D; line-height: 1.6;">
            {content}
        </div>
        {f'<div style="margin-top: 12px; font-size: 11px; color: #6B7280; font-family: \'JetBrains Mono\';">{footer_text}</div>' if footer_text else ''}
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)