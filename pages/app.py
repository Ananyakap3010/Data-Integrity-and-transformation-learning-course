import streamlit as st
import pandas as pd
import random

# ==========================================
# PAGE CONFIGURATION & EXCELRA THEME
# ==========================================
st.set_page_config(page_title="Excelra DI Investigation", page_icon="🔍", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #fdf5f7; }
    h1, h2, h3 { color: #b0005b; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }

    .stTabs [data-baseweb="tab-list"] { gap: 8px; }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #ffffff;
        border-radius: 8px 8px 0px 0px;
        box-shadow: 0px -2px 5px rgba(0,0,0,0.05);
        color: #4a4a4a;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] { background-color: #b0005b !important; color: white !important; }

    .evidence-card {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        border-left: 5px solid #b0005b;
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    div[data-testid="stSidebar"] { background-color: #ffffff; border-right: 2px solid #f8bbd0; }

    .game-hero {
        background: linear-gradient(135deg, #2E1437 0%, #7B1FA2 55%, #C2185B 100%);
        border-radius: 22px;
        padding: 28px 30px;
        margin-bottom: 20px;
        color: white;
        box-shadow: 0 18px 40px -18px rgba(123,31,162,0.45);
    }
    .game-hero h1 { color: white; margin: 6px 0 4px 0; }
    .game-hero p { opacity: 0.9; margin: 0; }
    .game-pill {
        display:inline-block; background: rgba(255,255,255,0.15);
        border: 1px solid rgba(255,255,255,0.3); border-radius: 999px;
        padding: 4px 12px; font-size: 12px; font-weight: 700; margin-right: 8px;
    }

    .case-file-card {
        background: #fff;
        border: 1px solid #f3b8d4;
        border-radius: 16px;
        padding: 18px 20px;
        margin-bottom: 16px;
        box-shadow: 0 6px 18px -12px rgba(176,0,91,0.15);
    }

    .checklist-item {
        display:flex; align-items:center; gap:8px;
        font-size: 0.85rem; padding: 4px 0; color:#5a1336;
    }
    .checklist-done { color:#16A34A; font-weight:700; }

    .score-badge {
        display:inline-block;
        background: linear-gradient(135deg,#fff6fa,#fce4ef);
        border: 1.5px solid #f2b9d3;
        border-radius: 14px;
        padding: 10px 16px;
        font-weight: 700;
        color: #b0005b;
    }

    .breakdown-row {
        border-radius: 12px; padding: 10px 14px; margin-bottom: 8px;
        font-size: 0.85rem; border: 1px solid #f3b8d4;
    }
    .breakdown-guilty { background:#fff0f0; border-color:#f3b0b0; }
    .breakdown-decoy { background:#fff9e6; border-color:#f0dca0; }
    .breakdown-clean { background:#f2fbf5; border-color:#bfe8cc; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# BACK TO DASHBOARD
# ==========================================
top_left, top_right = st.columns([5, 1])
with top_right:
    if st.button("🏠 Back to Dashboard", use_container_width=True):
        st.switch_page("pages/00_Dashboard.py")

# ==========================================
# VIOLATION TYPE LIBRARY
# ==========================================
# Real, gradable violation types the case can contain.
VIOLATION_INFO = {
    "accuracy": {
        "label": "Lack of Accuracy (Falsified data to meet inclusion criteria)",
        "capa": "Issue query to site to correct CRF to match Source & investigate fraud.",
    },
    "attributability": {
        "label": "Lack of Attributability (Shared Passwords / Impersonation)",
        "capa": "Retrain staff on password sharing & invalidate backdated entries.",
    },
    "traceability": {
        "label": "Lack of Traceability (Missing Audit Trail for a data change)",
        "capa": "Log IT ticket for broken audit trail system & quarantine patient data.",
    },
}

# Distractor options that sound plausible but are NEVER actually present.
# Selecting these costs points — they exist to test real understanding,
# not just "select everything that looks bad."
DISTRACTOR_VIOLATIONS = [
    "Lack of Legibility (Illegible handwritten entries)",
    "Lack of Consistency (Conflicting units never reconciled)",
]
DISTRACTOR_CAPAS = [
    "Immediately unblind the study and issue a public press release.",
    "Terminate the Principal Investigator without internal review.",
]

# ==========================================
# GAME STATE & DATA GENERATION
# ==========================================
def build_case():
    """Builds one full randomized case: 2-3 genuine violations hidden
    among decoy patients whose data LOOKS suspicious but has a
    legitimate, documented explanation, plus a pool of clean patients."""

    patients = [f"100{i}" for i in range(1, 16)]  # 15 patients now, not 10
    random.shuffle(patients)

    guilty_count = random.choice([2, 3])
    chosen_types = random.sample(list(VIOLATION_INFO.keys()), k=guilty_count)
    guilty_patients = patients[:guilty_count]
    guilty_map = dict(zip(guilty_patients, chosen_types))  # patient -> type

    decoy_count = random.choice([2, 3])
    decoy_pool = ["legit_correction", "legit_late_entry", "legit_unit_diff"]
    decoy_types = random.sample(decoy_pool, k=min(decoy_count, len(decoy_pool)))
    decoy_patients = patients[guilty_count:guilty_count + len(decoy_types)]
    decoy_map = dict(zip(decoy_patients, decoy_types))

    clean_patients = patients[guilty_count + len(decoy_types):]

    investigators = ["Dr. Smith (Site 1)", "Dr. Jones (Site 2)", "Dr. Maya (Site 3)"]

    db = {"patients": [], "crf": [], "audit": [], "emails": [], "source": []}

    for p in patients:
        site = random.choice(investigators)
        base_hb = round(random.uniform(11.5, 15.0), 1)
        db["patients"].append({
            "Patient ID": p, "Site": site, "Status": "Active",
            "Treatment Arm": random.choice(["Drug A", "Placebo"])
        })

        source_hb = base_hb
        crf_hb = base_hb
        entry_ts = "2026-06-11 09:00"
        entry_user = f"Coordinator_{random.choice(['J','K','L'])}"
        audit_rows = []
        source_note = ""

        if p in guilty_map:
            v_type = guilty_map[p]

            if v_type == "accuracy":
                source_hb = 9.2  # fails eligibility
                crf_hb = 11.2    # falsified to pass
                audit_rows = [
                    {"Timestamp": "2026-06-11 09:00", "User": entry_user, "Action": "Data Entered",
                     "Old Value": "NULL", "New Value": 9.2, "Reason": "Initial Entry"},
                    {"Timestamp": "2026-06-12 11:15", "User": entry_user, "Action": "Data Modified",
                     "Old Value": 9.2, "New Value": 11.2, "Reason": "Transcription Error correction"},
                ]

            elif v_type == "attributability":
                entry_ts = "2026-06-14 14:30"  # entered during vacation
                audit_rows = [
                    {"Timestamp": entry_ts, "User": entry_user, "Action": "Data Entered",
                     "Old Value": "NULL", "New Value": crf_hb, "Reason": "Initial Entry"},
                ]
                db["emails"].append({
                    "Date": "2026-06-12", "From": f"{entry_user}@site.com",
                    "To": "trial_manager@excelra.com", "Subject": "Out of Office",
                    "Body": "I will be on a remote camping trip with zero internet access "
                            "from June 13th to June 16th. Dr. Smith has my login if anything "
                            "urgent needs entering."
                })

            elif v_type == "traceability":
                crf_hb = 12.5
                source_hb = 10.1
                audit_rows = [
                    {"Timestamp": "2026-06-11 09:00", "User": "SYSTEM", "Action": "Record Created",
                     "Old Value": "NULL", "New Value": "NULL", "Reason": "Auto"},
                ]
                # No entry documenting the CRF value ever being set — that's the gap.

        elif p in decoy_map:
            d_type = decoy_map[p]

            if d_type == "legit_correction":
                # Looks like a falsified value at first glance, but the audit
                # trail shows a *same-day*, properly reasoned QC catch by the
                # *same authorized user* — this is a documented correction,
                # not a violation.
                source_hb = round(base_hb - 0.1, 1)
                crf_hb = base_hb
                audit_rows = [
                    {"Timestamp": "2026-06-11 09:00", "User": entry_user, "Action": "Data Entered",
                     "Old Value": "NULL", "New Value": round(base_hb - 0.1, 1), "Reason": "Initial Entry"},
                    {"Timestamp": "2026-06-11 09:40", "User": entry_user, "Action": "Data Modified",
                     "Old Value": round(base_hb - 0.1, 1), "New Value": base_hb,
                     "Reason": "Second-reviewer QC catch — rounding error, same-day correction"},
                ]

            elif d_type == "legit_late_entry":
                # Looks like a backdated/suspicious entry, but there's a
                # legitimate IT outage on record — same user, no impersonation.
                entry_ts = "2026-06-15 10:00"
                audit_rows = [
                    {"Timestamp": entry_ts, "User": entry_user, "Action": "Data Entered",
                     "Old Value": "NULL", "New Value": crf_hb, "Reason": "Entered after IT Ticket #4521 outage resolved"},
                ]
                db["emails"].append({
                    "Date": "2026-06-13", "From": "it_support@excelra.com",
                    "To": f"{entry_user}@site.com", "Subject": "IT Ticket #4521 — CTMS Outage",
                    "Body": f"CTMS access for Site is down June 13-14 for scheduled maintenance. "
                            f"{entry_user}, please log data once access is restored and reference this ticket."
                })

            elif d_type == "legit_unit_diff":
                # Looks like a source/CRF mismatch, but it's a documented
                # unit conversion (mmol/L vs g/dL), not a falsification.
                source_mmol = round(base_hb * 0.6206, 2)
                source_hb = source_mmol
                crf_hb = base_hb
                source_note = " (units: mmol/L — see metadata for conversion factor 0.6206)"
                audit_rows = [
                    {"Timestamp": "2026-06-11 09:00", "User": entry_user, "Action": "Data Entered",
                     "Old Value": "NULL", "New Value": base_hb,
                     "Reason": "Converted from source mmol/L per site SOP-114 unit conversion table"},
                ]

        else:
            audit_rows = [
                {"Timestamp": entry_ts, "User": entry_user, "Action": "Data Entered",
                 "Old Value": "NULL", "New Value": crf_hb, "Reason": "Initial Entry"},
            ]

        for row in audit_rows:
            db["audit"].append({"Patient ID": p, **row})

        db["source"].append({
            "Patient ID": p, "Document Type": "Lab Report PDF",
            "Recorded Value": f"Hemoglobin: {source_hb} g/dL{source_note}", "Date": "2026-06-10"
        })
        db["crf"].append({
            "Patient ID": p, "Visit": "Screening", "Form": "Hematology",
            "Field": "Hemoglobin", "Value": crf_hb, "Status": "Verified"
        })

        # Background noise emails, unrelated to guilt or innocence.
        if random.random() > 0.6:
            db["emails"].append({
                "Date": f"2026-06-{random.randint(1,9):02d}",
                "From": f"site_staff_{random.randint(1,5)}@site.com",
                "To": "monitor@excelra.com",
                "Subject": f"Query regarding Patient {p}",
                "Body": "Can you confirm if the screening window can be extended by 1 day?"
            })

    return {
        "db": {k: pd.DataFrame(v) for k, v in db.items()},
        "guilty_map": guilty_map,
        "decoy_map": decoy_map,
        "clean_patients": clean_patients,
        "all_patients": patients,
    }


def initialize_game():
    if 'case' not in st.session_state:
        st.session_state.case = build_case()
        st.session_state.game_active = True
        st.session_state.notebook = ""
        st.session_state.score_penalty = 0
        st.session_state.hints_used = 0
        st.session_state.tabs_visited = set()
        st.session_state.game_reward_given = False
        st.session_state.submitted_once = False

    # Belt-and-suspenders for sessions started on an older version of this file.
    st.session_state.setdefault('game_active', True)
    st.session_state.setdefault('notebook', "")
    st.session_state.setdefault('score_penalty', 0)
    st.session_state.setdefault('hints_used', 0)
    st.session_state.setdefault('tabs_visited', set())
    st.session_state.setdefault('game_reward_given', False)
    st.session_state.setdefault('submitted_once', False)


initialize_game()
case = st.session_state.case
db = case["db"]
guilty_map = case["guilty_map"]
decoy_map = case["decoy_map"]

correct_patients = set(guilty_map.keys())
correct_violation_types = set(guilty_map.values())
correct_violation_labels = {VIOLATION_INFO[t]["label"] for t in correct_violation_types}
correct_capa_labels = {VIOLATION_INFO[t]["capa"] for t in correct_violation_types}

current_score = max(0, 100 - st.session_state.score_penalty)

# ==========================================
# HERO
# ==========================================
st.markdown(f"""
<div class="game-hero">
    <span class="game-pill">🔍 Bonus Investigation</span>
    <span class="game-pill">🏆 Case NC-014-B</span>
    <span class="game-pill">⚠ {len(correct_patients)} violations hidden this case</span>
    <h1>🧬 The CTMS Cold Case</h1>
    <p>This case has <b>{len(correct_patients)} genuine Data Integrity violations</b> AND
    {len(decoy_map)} patients whose data <i>looks</i> suspicious but has a legitimate,
    documented explanation. Selecting a decoy costs you points — read every tab carefully
    before you accuse anyone.</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:
    st.title("🕵️ Investigation Dashboard")
    st.markdown("**Case ID:** NC-014-B")
    st.markdown("**Objective:** Identify every genuine violation — and don't accuse the innocent.")

    st.markdown(f'<div class="score-badge">⭐ Score: {current_score}/100</div>', unsafe_allow_html=True)

    st.divider()

    st.subheader("📋 Evidence Checklist")
    tab_names = {
        "patients": "👤 Patients",
        "source": "📋 Source Docs",
        "crf": "📝 CRF Records",
        "audit": "📜 Audit Trail",
        "emails": "📧 Emails",
    }
    for key, label in tab_names.items():
        visited = key in st.session_state.tabs_visited
        icon = "✅" if visited else "⬜"
        css = "checklist-done" if visited else ""
        st.markdown(f'<div class="checklist-item {css}">{icon} {label}</div>', unsafe_allow_html=True)

    st.divider()

    st.subheader("🕵️ Investigator Notebook")
    st.session_state.notebook = st.text_area(
        "Jot down suspicious IDs or timestamps here:",
        value=st.session_state.notebook,
        height=130,
    )

    st.divider()

    st.subheader("💡 Maya's Hint System")
    if st.button("Request Hint (-8 pts)", use_container_width=True):
        st.session_state.hints_used += 1
        st.session_state.score_penalty += 8
        hints_pool = [
            "Maya: Don't stop at the first suspicious patient — this case has more than one violation.",
            "Maya: A value being *corrected* isn't automatically a violation. Check who made the change, when, and whether the reason holds up.",
            "Maya: If a source value looks mismatched, check whether it might just be recorded in different units.",
            "Maya: A late entry isn't damning by itself — cross-check the Emails tab for a legitimate reason like an IT outage before assuming impersonation.",
            "Maya: Some patients are completely clean. Don't feel pressured to flag someone just because you've been staring at their record a while.",
        ]
        st.warning(random.choice(hints_pool))

    st.markdown(f"**Hints Used:** {st.session_state.hints_used}")

    st.divider()
    if st.button("🏠 Back to Dashboard", use_container_width=True, key="sidebar_back"):
        st.switch_page("pages/00_Dashboard.py")

# ==========================================
# MAIN DASHBOARD INTERFACE
# ==========================================
st.markdown("""
<div class="case-file-card">
👩‍💼 <b>Morgan (Lead Auditor):</b> <i>"This case is messier than usual — some records that look
falsified turn out to be properly documented corrections, and some genuine violations are
hiding behind ordinary-looking data. Cross-reference every tab, and submit only the
patients and principles you can actually defend."</i>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "👤 Patients", "📋 Source Docs", "📝 CRF Records", "📜 Audit Trail", "📧 Emails", "📁 Final Decision"
])

with tab1:
    st.session_state.tabs_visited.add("patients")
    st.subheader("Enrolled Patients")
    st.dataframe(db["patients"], use_container_width=True, hide_index=True)

with tab2:
    st.session_state.tabs_visited.add("source")
    st.subheader("Scanned Source Documents")
    st.markdown("These represent the raw, unedited PDFs directly from the medical facilities. Watch the units.")
    search_pt = st.selectbox("Select Patient to view Source Doc:", db["patients"]["Patient ID"].tolist(), key="source_pt")
    source_data = db["source"][db["source"]["Patient ID"] == search_pt]
    st.table(source_data)

with tab3:
    st.session_state.tabs_visited.add("crf")
    st.subheader("Electronic Case Report Forms (eCRF)")
    st.markdown("Data entered into the system for trial analysis. Compare every value against Source Docs.")
    st.dataframe(db["crf"], use_container_width=True, hide_index=True)

with tab4:
    st.session_state.tabs_visited.add("audit")
    st.subheader("System Audit Trail (Part 11 Compliant)")
    st.markdown("Tracks who, what, when, and why for every data point. Read the 'Reason' column closely.")
    st.dataframe(db["audit"], use_container_width=True, hide_index=True)

with tab5:
    st.session_state.tabs_visited.add("emails")
    st.subheader("Site Communication (Emails)")
    st.dataframe(db["emails"], use_container_width=True, hide_index=True)

with tab6:
    st.subheader("Submit Your Investigation Report")

    tabs_checked = len(st.session_state.tabs_visited)
    if tabs_checked < 5:
        st.caption(f"📋 You've reviewed {tabs_checked}/5 evidence tabs. Review all of them before submitting.")

    with st.form("final_decision"):
        st.markdown("### Case Submission — select ALL that apply")

        selected_patients = st.multiselect(
            "1. Which Patient ID(s) have a genuine Data Integrity violation? "
            "(This case has more than one — but not every suspicious-looking patient is guilty.)",
            options=db["patients"]["Patient ID"].tolist(),
        )

        violation_options = [VIOLATION_INFO[t]["label"] for t in VIOLATION_INFO] + DISTRACTOR_VIOLATIONS
        selected_violations = st.multiselect(
            "2. Which ALCOA+ principles were genuinely violated in this case?",
            options=violation_options,
        )

        capa_options = [VIOLATION_INFO[t]["capa"] for t in VIOLATION_INFO] + DISTRACTOR_CAPAS
        selected_capas = st.multiselect(
            "3. Which Corrective Actions (CAPAs) are actually warranted?",
            options=capa_options,
        )

        submit = st.form_submit_button("🔒 Submit Findings to Morgan", use_container_width=True)

    # ==========================================
    # EVALUATION LOGIC — partial credit per question
    # ==========================================
    def score_multiselect(selected, correct_set, weight):
        selected_set = set(selected)
        correct_hits = len(selected_set & correct_set)
        wrong_hits = len(selected_set - correct_set)
        raw = correct_hits - wrong_hits
        if not correct_set:
            return weight if not selected_set else 0
        pct = max(0.0, min(1.0, raw / len(correct_set)))
        return pct * weight

    if submit:
        st.session_state.submitted_once = True

        patients_exact_match = (set(selected_patients) == correct_patients)
        violations_exact_match = (set(selected_violations) == correct_violation_labels)

        q1 = score_multiselect(selected_patients, correct_patients, 40)
        q2 = score_multiselect(selected_violations, correct_violation_labels, 35)
        q3 = score_multiselect(selected_capas, correct_capa_labels, 25)

        raw_score = q1 + q2 + q3
        final_score = max(0, round(raw_score) - st.session_state.score_penalty)
        final_score = min(final_score, 100)

        case_solved = patients_exact_match and violations_exact_match

        if case_solved:
            st.success("### CASE CLOSED")
            st.markdown(f"""
            <div class="evidence-card">
                <h4>✔ All Guilty Patients Identified</h4>
                <p>You correctly flagged: <b>{', '.join(sorted(correct_patients))}</b>.</p>
                <h4>✔ ALCOA+ Violations Confirmed</h4>
                <p>{'<br>'.join(sorted(correct_violation_labels))}</p>
                <h4>🏁 Final Score: {final_score}/100</h4>
                <p>Morgan says: "Excellent work, Investigator. You didn't just find the violations —
                you correctly cleared the innocent-looking-but-guilty and guilty-looking-but-innocent
                records too. That's real investigative discipline."</p>
            </div>
            """, unsafe_allow_html=True)
            st.balloons()

            if not st.session_state.game_reward_given:
                st.session_state.game_reward_given = True
                try:
                    st.session_state.xp = st.session_state.get("xp", 0) + final_score // 2
                    clue_name = f"🎮 CTMS Cold Case Solved ({len(correct_patients)} violations)"
                    if "collected_clues" in st.session_state and clue_name not in st.session_state.collected_clues:
                        st.session_state.collected_clues.append(clue_name)
                    st.toast(f"⭐ +{final_score // 2} XP Earned for solving the case!")
                except Exception:
                    pass

            col1, col2 = st.columns(2)
            with col1:
                if st.button("🔁 Start New Case (Randomize Scenario)", use_container_width=True):
                    for key in ["case", "game_active", "notebook", "score_penalty", "hints_used",
                                "tabs_visited", "game_reward_given", "submitted_once"]:
                        st.session_state.pop(key, None)
                    st.rerun()
            with col2:
                if st.button("🏠 Back to Dashboard", use_container_width=True, key="win_back"):
                    st.switch_page("pages/00_Dashboard.py")

        else:
            st.error("### INVESTIGATION INCOMPLETE")
            st.markdown(f"""
            Morgan says: *"Close, but the FDA auditor won't accept a partial case. Score so far: **{final_score}/100**."*
            """)
            missed_patients = correct_patients - set(selected_patients)
            wrong_patients = set(selected_patients) - correct_patients
            if missed_patients:
                st.write(f"❌ You missed at least one guilty patient. ({len(missed_patients)} still unaccounted for.)")
            if wrong_patients:
                st.write(f"❌ You accused {len(wrong_patients)} patient(s) whose data has a legitimate explanation — check the Audit Trail reasons again.")
            if set(selected_violations) != correct_violation_labels:
                st.write("❌ Your selected ALCOA+ principles don't fully match the evidence — some may be missing or shouldn't be there.")
            st.warning("Review the tabs again. This case has multiple genuine violations AND look-alike decoys — both matter.")

    # -------------------------------------------------
    # Case breakdown — shown after first submit attempt,
    # regardless of pass/fail, so every playthrough is a
    # learning moment even if the player didn't win.
    # -------------------------------------------------
    if st.session_state.submitted_once:
        with st.expander("📖 Full Case Breakdown (review — available after your first submission)"):
            for p in case["all_patients"]:
                if p in guilty_map:
                    v = guilty_map[p]
                    st.markdown(f"""
                    <div class="breakdown-row breakdown-guilty">
                    <b>🔴 Patient {p} — GENUINE VIOLATION</b><br>
                    {VIOLATION_INFO[v]['label']}
                    </div>
                    """, unsafe_allow_html=True)
                elif p in decoy_map:
                    d = decoy_map[p]
                    explanation = {
                        "legit_correction": "Value was corrected same-day by the same authorized user, with a documented QC reason — a properly handled correction, not a violation.",
                        "legit_late_entry": "Entry was late, but a documented IT outage (see Emails) explains the delay — no impersonation occurred.",
                        "legit_unit_diff": "Source and CRF appeared to mismatch, but the source was recorded in different units with a documented conversion — no falsification.",
                    }[d]
                    st.markdown(f"""
                    <div class="breakdown-row breakdown-decoy">
                    <b>🟡 Patient {p} — LOOKS SUSPICIOUS, BUT CLEAN</b><br>
                    {explanation}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="breakdown-row breakdown-clean">
                    <b>🟢 Patient {p} — CLEAN</b><br>
                    No anomalies of any kind.
                    </div>
                    """, unsafe_allow_html=True)