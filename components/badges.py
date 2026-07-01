# components/badges.py
import streamlit as st

def render_badge_unlock(badge_id: str, label: str, icon: str, task_context: str):
    """Registers and triggers a visual celebration when a major milestone badge is unlocked."""
    unlocked_list = st.session_state.get("badges_unlocked", [])
    
    if badge_id not in unlocked_list:
        unlocked_list.append(badge_id)
        st.session_state["badges_unlocked"] = unlocked_list
        
        st.balloons()
        badge_html = f"""
        <div style="
            background: linear-gradient(135deg, #FFF7FB 0%, #FFFFFF 100%);
            border: 2px solid #7C4DFF;
            border-radius: 16px;
            padding: 20px;
            margin: 16px 0;
            text-align: center;
            box-shadow: 0 10px 30px rgba(124, 77, 255, 0.12);
            animation: scaleUp 0.4s ease-out;
        ">
            <div style="font-size: 40px; margin-bottom: 8px;">{icon}</div>
            <span style="font-size: 11px; font-weight: 700; color: #7C4DFF; text-transform: uppercase; letter-spacing: 1px;">
                🏆 Achievement Earned
            </span>
            <h4 style="margin: 4px 0; font-family: 'Poppins'; font-size: 18px; color: #2D2D2D;">{label}</h4>
            <p style="margin: 0; font-size: 13px; color: #6B7280;">{task_context}</p>
        </div>
        """
        st.markdown(badge_html, unsafe_allow_html=True)