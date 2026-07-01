import streamlit as st


def render_top_navbar():
    """Renders the top application navigation interface with gamification metrics."""
    xp = st.session_state.get("xp", 0)
    level = st.session_state.get("level", 1)
    learner = st.session_state.get("learner_name", "Investigator")
    initial = learner[0].upper() if learner else "X"

    html = f"""
    <div style="
        display: flex; justify-content: space-between; align-items: center;
        background: rgba(255, 255, 255, 0.9); padding: 12px 24px;
        border-bottom: 1px solid #F3D8E6; margin-bottom: 24px;
        border-radius: 12px; box-shadow: 0 4px 12px rgba(255,79,163,0.05);
    ">
        <div style="display: flex; align-items: center; gap: 12px;">
            <span style="font-size: 24px;">🧬</span>
            <div>
                <div style="font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 16px; color: #2D2D2D;">
                    Excelra <span style="color: #FF4FA3;">AI Lab</span>
                </div>
            </div>
        </div>

        <div style="display: flex; align-items: center; gap: 20px;">
            <div style="background: rgba(255, 79, 163, 0.08); padding: 6px 14px; border-radius: 20px; color: #FF4FA3; font-weight: 600;">
                ✨ {xp} XP
            </div>
            <div style="background: rgba(124, 77, 255, 0.08); padding: 6px 14px; border-radius: 20px; color: #7C4DFF; font-weight: 600;">
                🕵️‍♂️ LVL {level}
            </div>
            <div style="width: 32px; height: 32px; background: linear-gradient(135deg, #FF4FA3, #7C4DFF); border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">
                {initial}
            </div>
        </div>
    </div>
    """

    st.markdown(html, unsafe_allow_html=True)
