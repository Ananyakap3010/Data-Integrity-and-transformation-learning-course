# ==========================================================
# components/sidebar.py
# ==========================================================

import streamlit as st
from utils.session import update_badges

# ----------------------------------------------------------
# PAGE PATH CONFIG
# ----------------------------------------------------------
# NOTE: Your pages/ folder (per the screenshot) has 00_Login.py,
# NOT 00_Dashboard.py. This constant is almost certainly wrong —
# I've left it as-is but flagged it. Tell me what the "Dashboard"
# button should actually open and I'll fix the path.
# ----------------------------------------------------------

DASHBOARD_PAGE = "pages/00_Dashboard.py"  # <-- likely wrong, see note above

MODULE_PAGES = {
    1: "pages/01_Module_Introduction.py",
    2: "pages/02_Module_2_Business_Overview.py",
    3: "pages/03_Module_3_End_to_End_Process.py",
    4: "pages/04_Module_4_Key_Terminologies.py",
    5: "pages/05_Module_5_Stakeholders.py",
    6: "pages/06_Module_6_Data_Landscape.py",
    7: "pages/07_Module_7_Industry_Standards.py",
    8: "pages/08_Module_8_Technology_Ecosystem.py",
    9: "pages/09_Module_9_Current_Challenges.py",
    10: "pages/10_Module_10_Data_Engineering_AI.py",
    11: "pages/11_Module_11_Summary.py",
    12: "pages/12_Module_12_References.py",
    13: "pages/13_Final_Assessment.py",
}

CERTIFICATE_PAGE = "pages/14_Certificate.py"
ACADEMY_PAGE = "pages/other_courses.py"
GAME_PAGE = "pages/Game.py"  # NEW: create this page in your project

MODULE_LABELS = {
    1: "Module Introduction",
    2: "Business Overview",
    3: "End to End Process",
    4: "Key Terminologies",
    5: "Stakeholders",
    6: "Data Landscape",
    7: "Industry Standards",
    8: "Technology Ecosystem",
    9: "Current Challenges",
    10: "Data Engineering & AI",
    11: "Summary",
    12: "References",
    13: "Final Assessment",
}

# ----------------------------------------------------------
# BADGE CONFIG — SINGLE SOURCE OF TRUTH
# ----------------------------------------------------------
TOTAL_STAGES = 13  # 12 Learning Missions + Final Assessment

BADGE_CONFIG = [
    (3, "🥉", "Foundation Investigator"),
    (6, "🥈", "Data Integrity Detective"),
    (9, "🥇", "Compliance Specialist"),
    (12, "🏆", "Excelra Master Investigator"),
]
FINAL_BADGE = ("👑", "Master Investigator")  # unlocked on Final Assessment passed

RANK_THRESHOLDS = [
    (50, "🥉 Rookie Investigator"),
    (125, "🥈 Evidence Hunter"),
    (200, "🥇 Data Detective"),
    (275, "🏅 Senior Investigator"),
]
RANK_MAX = "🏆 Chief Investigator"


def _safe_switch_page(page_path: str, label: str):
    """Navigate to a page, or show a warning instead of crashing
    if the guessed filename doesn't exist in this project."""
    try:
        st.switch_page(page_path)
    except Exception:
        st.warning(
            f"Couldn't find the page for '{label}' at `{page_path}`. "
            f"Update the path in components/sidebar.py."
        )


def _is_assessment_passed(completed_modules) -> bool:
    if st.session_state.get("assessment_passed"):
        return True
    if st.session_state.get("final_assessment_passed"):
        return True
    return 13 in completed_modules


def _compute_progress_state():
    """Single source of truth: derives every progress-related value
    (XP, level, rank, progress, badges, current mission/stage,
    certificate eligibility) from `completed_modules` + assessment
    status."""

    completed_modules = st.session_state.get("completed_modules", [])
    completed_count = len(completed_modules)
    assessment_passed = _is_assessment_passed(completed_modules)

    current_module = st.session_state.get("current_module", 1)
    if current_module in completed_modules or current_module < 1:
        current_module = next(
            (m for m in range(1, 14) if m not in completed_modules), 13
        )

    stage_count = min(completed_count, TOTAL_STAGES)
    progress = stage_count / TOTAL_STAGES

    xp = st.session_state.get("xp", 0)
    level = st.session_state.get("level", 1)

    rank = RANK_MAX
    for threshold, label in RANK_THRESHOLDS:
        if xp < threshold:
            rank = label
            break

    badges = []
    for threshold, icon, name in BADGE_CONFIG:
        if completed_count >= threshold:
            badges.append(f"{icon} {name}")
    if assessment_passed:
        icon, name = FINAL_BADGE
        badges.append(f"{icon} {name}")

    st.session_state["badges"] = badges
    st.session_state["current_module"] = current_module

    return {
        "completed_modules": completed_modules,
        "completed_count": completed_count,
        "assessment_passed": assessment_passed,
        "current_module": current_module,
        "stage_count": stage_count,
        "progress": progress,
        "xp": xp,
        "level": level,
        "rank": rank,
        "badges": badges,
    }


def _run_badge_hooks_once_per_change(completed_modules, assessment_passed):
    """FIX for repeated notifications:
    update_badges() (and whatever toast/balloon it fires) previously ran
    on EVERY rerun, which in Streamlit means every single button click —
    so any "you earned a badge!" notification inside it re-fired constantly.

    We now only invoke it when the underlying progress actually changed
    since the last render, using a snapshot stored in session_state.
    """
    snapshot = (tuple(sorted(completed_modules)), assessment_passed)
    prev_snapshot = st.session_state.get("_progress_snapshot")

    if prev_snapshot != snapshot:
        update_badges()  # legacy persistence hook — only runs on real change now
        st.session_state["_progress_snapshot"] = snapshot


def _announce_new_badges(badges):
    """Only toast for badges the learner hasn't already been shown."""
    shown = set(st.session_state.get("_shown_badges", []))
    new_badges = [b for b in badges if b not in shown]
    for b in new_badges:
        st.toast(f"Achievement unlocked: {b}", icon="🏅")
    if new_badges:
        st.session_state["_shown_badges"] = list(shown.union(new_badges))


def show_sidebar():

    with st.sidebar:

        state = _compute_progress_state()
        completed_modules = state["completed_modules"]
        completed_count = state["completed_count"]
        current_module = state["current_module"]
        progress = state["progress"]
        xp = state["xp"]
        level = state["level"]
        rank = state["rank"]
        badges = state["badges"]
        assessment_passed = state["assessment_passed"]

        # Run legacy hook only on real progress change (fixes repeat notifications)
        _run_badge_hooks_once_per_change(completed_modules, assessment_passed)
        # Announce only genuinely new badges (also fixes repeat notifications)
        _announce_new_badges(badges)

        # -------------------------------------------------
        # Sidebar-scoped styling
        # -------------------------------------------------

        st.markdown(
            """
            <style>
            :root {
                --sb-pink: #b0005b;
                --sb-pink-soft: rgba(176,0,91,0.12);
                --sb-green: #16a34a;
                --sb-green-soft: rgba(22,163,74,0.12);
                --sb-grey: #9ca3af;
                --sb-grey-soft: rgba(156,163,175,0.10);
                --sb-purple: #7c3aed;
                --sb-purple-soft: rgba(124,58,237,0.12);
                --sb-gold: #d4a017;
                --sb-gold-soft: rgba(212,160,23,0.12);
                --sb-teal: #0d9488;
                --sb-teal-soft: rgba(13,148,136,0.12);
            }

            .sb-section-heading {
                text-transform: uppercase;
                letter-spacing: 0.06em;
                font-size: 0.72rem;
                font-weight: 700;
                opacity: 0.55;
                margin: 0.7rem 0 0.35rem 0;
            }

            .sb-profile-card {
                border-radius: 14px;
                padding: 0.9rem 1rem;
                background: linear-gradient(135deg, var(--sb-pink-soft), rgba(255,255,255,0));
                border: 1px solid rgba(176,0,91,0.18);
                margin-bottom: 0.6rem;
            }
            .sb-profile-name {
                font-weight: 700;
                font-size: 1.02rem;
                margin-bottom: 0.15rem;
            }
            .sb-profile-rank {
                display: inline-block;
                font-size: 0.78rem;
                font-weight: 600;
                color: var(--sb-pink);
                background: #fff;
                border: 1px solid var(--sb-pink);
                border-radius: 999px;
                padding: 0.15rem 0.6rem;
                margin-bottom: 0.55rem;
            }
            .sb-stat-grid {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 0.4rem;
            }
            .sb-stat {
                border-radius: 10px;
                padding: 0.4rem 0.55rem;
                font-size: 0.78rem;
                font-weight: 600;
            }
            .sb-stat-label { opacity: 0.65; font-weight: 500; font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.04em; }
            .sb-stat-xp   { background: var(--sb-purple-soft); color: var(--sb-purple); }
            .sb-stat-lvl  { background: var(--sb-purple-soft); color: var(--sb-purple); }
            .sb-stat-badge{ background: var(--sb-gold-soft);   color: var(--sb-gold);   }
            .sb-stat-evd  { background: var(--sb-teal-soft);   color: var(--sb-teal);   }

            .sb-progress-caption {
                font-size: 0.78rem;
                opacity: 0.7;
                margin-top: 0.25rem;
            }

            .sb-mission-item {
                border-radius: 10px;
                padding: 0.5rem 0.8rem;
                margin-bottom: 0.32rem;
                font-size: 0.88rem;
                font-weight: 600;
                display: flex;
                align-items: center;
                gap: 0.5rem;
                transition: all 0.15s ease-in-out;
            }
            .sb-mission-completed {
                background: var(--sb-green-soft);
                color: var(--sb-green);
                border: 1px solid rgba(22,163,74,0.25);
            }
            .sb-mission-current {
                background: var(--sb-pink);
                color: #ffffff;
                border: 1px solid var(--sb-pink);
                box-shadow: 0 2px 10px rgba(176,0,91,0.28);
            }
            .sb-mission-locked {
                background: var(--sb-grey-soft);
                color: var(--sb-grey);
                border: 1px dashed rgba(156,163,175,0.4);
                font-weight: 500;
            }

            div[data-testid="stSidebar"] button {
                border-radius: 10px !important;
                font-weight: 600 !important;
            }
            div[data-testid="stSidebar"] button:hover {
                border-color: var(--sb-pink) !important;
                color: var(--sb-pink) !important;
            }

            .sb-badge-pill {
                display: inline-block;
                background: var(--sb-gold-soft);
                color: var(--sb-gold);
                border: 1px solid rgba(212,160,23,0.35);
                border-radius: 999px;
                padding: 0.25rem 0.7rem;
                font-size: 0.8rem;
                font-weight: 600;
                margin: 0.15rem 0.3rem 0.15rem 0;
            }

            .sb-preview-item {
                opacity: 0.6;
                font-size: 0.82rem;
                padding: 0.15rem 0.75rem;
            }

            /* Completed-module buttons get the same green treatment as
               the static div used to have, but stay clickable */
            div[data-testid="stSidebar"] button[kind="secondary"].sb-completed-btn {
                background: var(--sb-green-soft) !important;
                color: var(--sb-green) !important;
                border: 1px solid rgba(22,163,74,0.25) !important;
            }
            </style>
            """,
            unsafe_allow_html=True,
        )

        # -------------------------------------------------
        # Branding
        # -------------------------------------------------

        st.markdown("# 🕵️ Excelra")
        st.caption("Data Integrity Investigation Portal")

        st.divider()

        # -------------------------------------------------
        # Profile Card
        # -------------------------------------------------

        learner_name = st.session_state.get("learner_name", "Investigator")

        st.markdown(
            f"""
            <div class="sb-profile-card">
                <div class="sb-profile-name">👤 {learner_name}</div>
                <div class="sb-profile-rank">{rank}</div>
                <div class="sb-stat-grid">
                    <div class="sb-stat sb-stat-xp"><div class="sb-stat-label">⭐ XP</div>{xp}</div>
                    <div class="sb-stat sb-stat-lvl"><div class="sb-stat-label">🏆 Level</div>{level}</div>
                    <div class="sb-stat sb-stat-badge"><div class="sb-stat-label">🏅 Badges</div>{len(badges)}</div>
                    <div class="sb-stat sb-stat-evd"><div class="sb-stat-label">📂 Evidence</div>{len(st.session_state.get("collected_clues", []))}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.progress(progress)
        st.markdown(
            f'<div class="sb-progress-caption">{state["stage_count"]}/{TOTAL_STAGES} Stages Completed '
            f'(12 Missions + Final Assessment)</div>',
            unsafe_allow_html=True,
        )

        st.divider()

        # -------------------------------------------------
        # Dashboard
        # -------------------------------------------------

        if st.button("🏠 Dashboard", use_container_width=True, key="sb_dashboard"):
            _safe_switch_page(DASHBOARD_PAGE, "Dashboard")

        st.markdown('<div class="sb-section-heading">Learning</div>', unsafe_allow_html=True)
        st.markdown("**📖 Learning Journey**")

        # -------------------------------------------------
        # Learning Journey (Modules 1–13)
        # FIX: completed modules are now clickable too, so learners can
        # revisit / review anything they've already finished.
        # -------------------------------------------------

        for module_num in range(1, 14):
            icon = "📝" if module_num == 13 else "📘"
            label = MODULE_LABELS.get(module_num, f"Module {module_num}")
            display = f"{icon} Module {module_num}" + (" – Final Assessment" if module_num == 13 else "")

            is_completed = module_num in completed_modules
            is_current = module_num == current_module
            is_unlocked = (
                is_current
                or is_completed
                or module_num == 1
                or (module_num - 1) in completed_modules
            )

            if is_completed:
                # Clickable "completed" pill — lets learners revisit the module
                st.markdown(
                    '<div class="sb-completed-btn-wrap">', unsafe_allow_html=True,
                )
                if st.button(
                    f"✅ {display}",
                    use_container_width=True,
                    key=f"sb_module_{module_num}_completed",
                ):
                    _safe_switch_page(MODULE_PAGES.get(module_num, ""), label)
                st.markdown("</div>", unsafe_allow_html=True)
            elif is_current:
                if st.button(
                    f"👉 {display}",
                    use_container_width=True,
                    key=f"sb_module_{module_num}_current",
                ):
                    _safe_switch_page(MODULE_PAGES.get(module_num, ""), label)
            elif not is_unlocked:
                st.markdown(
                    f'<div class="sb-mission-item sb-mission-locked">🔒 Module {module_num} — {label}</div>',
                    unsafe_allow_html=True,
                )
            else:
                if st.button(display, use_container_width=True, key=f"sb_module_{module_num}"):
                    _safe_switch_page(MODULE_PAGES.get(module_num, ""), label)

        # -------------------------------------------------
        # Course Status
        # -------------------------------------------------

        st.caption(f"**Current Module:** {current_module} — {MODULE_LABELS.get(current_module, 'Unknown')}")
        st.caption(f"**Completed Modules:** {completed_count}/12")
        st.caption(f"**Remaining Modules:** {max(12 - completed_count, 0)}/12")

        st.divider()

        # -------------------------------------------------
        # Achievements
        # -------------------------------------------------

        st.markdown('<div class="sb-section-heading">Investigation</div>', unsafe_allow_html=True)
        st.markdown("**🏆 Achievements**")

        clues = st.session_state.get("collected_clues", [])
        if clues:
            st.success(f"Latest evidence: {clues[-1]}")
        else:
            st.caption("No evidence collected yet.")

        if badges:
            pills = "".join(f'<span class="sb-badge-pill">{b}</span>' for b in badges)
            st.markdown(pills, unsafe_allow_html=True)
        else:
            st.caption("No achievements unlocked yet.")

        cert_label = "📜 Certificate" if assessment_passed else "📝 Complete Final Assessment"
        if st.button(cert_label, use_container_width=True, key="sb_certificate"):
            if assessment_passed:
                _safe_switch_page(CERTIFICATE_PAGE, "Certificate")
            else:
                _safe_switch_page(MODULE_PAGES.get(13, ""), "Final Assessment")

        # -------------------------------------------------
        # NEW: Game unlock — appears once the certificate is earned
        # -------------------------------------------------
        if assessment_passed:
            st.markdown(
                '<div class="sb-badge-pill">🎮 Bonus Game Unlocked!</div>',
                unsafe_allow_html=True,
            )
            if st.button("🎮 Play the Investigation Game", use_container_width=True, key="sb_game"):
                _safe_switch_page("pages/app.py", "Investigation Game")

        st.divider()

        # -------------------------------------------------
        # Academy
        # -------------------------------------------------

        st.markdown('<div class="sb-section-heading">Academy</div>', unsafe_allow_html=True)

        if st.button("🎓 Excelra Learning Academy", use_container_width=True, key="sb_academy"):
            _safe_switch_page(ACADEMY_PAGE, "Excelra Learning Academy")

        st.caption("Explore upcoming learning paths")

        preview_courses = [
            "🧬 Drug Discovery",
            "💊 Drug Development Lifecycle",
            "🧪 Clinical Trials",
            "📊 Clinical Data Management",
            "🛡 Pharmacovigilance",
            "🏥 Healthcare Data Standards",
        ]

        for course in preview_courses:
            st.markdown(f'<div class="sb-preview-item">{course}</div>', unsafe_allow_html=True)

        st.divider()

        # -------------------------------------------------
        # Logout
        # -------------------------------------------------

        if st.button("🚪 Logout", use_container_width=True, key="sb_logout"):
            st.session_state["authenticated"] = False
            st.rerun()