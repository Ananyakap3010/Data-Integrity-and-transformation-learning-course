import streamlit as st
import streamlit.components.v1 as components
from utils.auth import require_authentication
from utils.theme import load_theme
from datetime import datetime
import uuid
from components.sidebar import show_sidebar
from io import BytesIO

show_sidebar()

# ---------------------------------------------------
# Authentication
# ---------------------------------------------------

require_authentication()

st.set_page_config(
    page_title="Certificate of Achievement",
    page_icon="🎓",
    layout="wide"
)

load_theme()

# ---------------------------------------------------
# Eligibility
# ---------------------------------------------------

if not st.session_state.get("certificate_ready", False):
    st.error("❌ Certificate Locked")
    st.info("""
Complete the Final Assessment with a passing score
to unlock your Certificate of Achievement.
""")
    if st.button("🏠 Return to Dashboard"):
        st.switch_page("pages/00_Dashboard.py")
    st.stop()

# ---------------------------------------------------
# Learner Information
# ---------------------------------------------------

learner   = st.session_state.get("learner_name", "Investigator")
xp        = st.session_state.get("xp", 0)
level     = st.session_state.get("level", 1)
score     = st.session_state.get("final_score", st.session_state.get("last_score", 20))
completion_date = datetime.now().strftime("%d %B %Y")

if "certificate_id" not in st.session_state:
    st.session_state.certificate_id = "NC-DI-" + str(uuid.uuid4())[:8].upper()

certificate_id = st.session_state.certificate_id

# ---------------------------------------------------
# Page header (outside the certificate card)
# ---------------------------------------------------

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700;900&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>
.cert-page-header{
    text-align:center;
    padding:18px 0 6px;
}
.cert-page-header h1{
    font-family:'Cinzel',serif;
    font-size:1.6rem;
    font-weight:700;
    color:#b0005b;
    letter-spacing:.12em;
    margin:0;
}
.cert-page-header p{
    font-family:'Cormorant Garamond',serif;
    font-size:1rem;
    color:#888;
    margin:4px 0 0;
    letter-spacing:.05em;
}
.cert-achievement-banner{
    background:linear-gradient(135deg,#1a1a2e 0%,#16213e 60%,#0f3460 100%);
    border:2px solid #D4AF37;
    border-radius:16px;
    padding:22px 32px;
    display:flex;
    align-items:center;
    gap:24px;
    margin:20px 0;
    box-shadow:0 8px 32px rgba(212,175,55,0.18);
}
.cert-achievement-seal{
    flex-shrink:0;
}
.cert-achievement-text h3{
    font-family:'Cinzel',serif;
    font-size:1.15rem;
    font-weight:700;
    color:#D4AF37;
    margin:0 0 4px;
    letter-spacing:.08em;
}
.cert-achievement-text p{
    font-family:'Cormorant Garamond',serif;
    font-size:1rem;
    color:#e0d6c8;
    margin:0;
    font-style:italic;
}
.cert-download-title{
    font-family:'Cinzel',serif;
    font-size:1.05rem;
    font-weight:700;
    color:#b0005b;
    letter-spacing:.08em;
    margin-bottom:12px;
}
.cert-transcript-row{
    display:flex;
    align-items:center;
    padding:8px 14px;
    border-radius:8px;
    gap:16px;
    font-family:'Cormorant Garamond',serif;
    font-size:1rem;
    border-bottom:1px solid rgba(212,175,55,0.15);
}
.cert-transcript-row:nth-child(even){
    background:rgba(212,175,55,0.04);
}
.cert-transcript-mod{
    font-family:'Cinzel',serif;
    font-size:.78rem;
    color:#B8860B;
    font-weight:700;
    min-width:82px;
}
.cert-transcript-topic{
    flex:1;
    color:#333;
}
.cert-transcript-status{
    color:#16a34a;
    font-size:.85rem;
    font-weight:600;
}
</style>
""", unsafe_allow_html=True)

# Page header
st.markdown("""
<div class="cert-page-header">
<h1>CERTIFICATE OF ACHIEVEMENT</h1>
<p>Excelra Investigation Learning Experience · Data Integrity Programme</p>
</div>
""", unsafe_allow_html=True)

# Achievement Banner
st.markdown(f"""
<div class="cert-achievement-banner">
<div class="cert-achievement-seal">
<svg width="72" height="72" viewBox="0 0 72 72" fill="none" xmlns="http://www.w3.org/2000/svg">
<polygon points="36,2 40,28 66,20 48,40 70,52 44,50 44,70 36,50 28,70 28,50 2,52 24,40 6,20 32,28" fill="#D4AF37" opacity=".18"/>
<circle cx="36" cy="36" r="28" fill="#1a1a2e" stroke="#D4AF37" stroke-width="2.5"/>
<circle cx="36" cy="36" r="22" fill="none" stroke="#D4AF37" stroke-width="1" stroke-dasharray="3 2"/>
<path d="M27 22h18v12a9 9 0 01-18 0V22z" fill="none" stroke="#D4AF37" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M27 26h-4a4 4 0 004 4" fill="none" stroke="#D4AF37" stroke-width="1.6"/>
<path d="M45 26h4a4 4 0 01-4 4" fill="none" stroke="#D4AF37" stroke-width="1.6"/>
<line x1="36" y1="43" x2="36" y2="48" stroke="#D4AF37" stroke-width="1.8"/>
<rect x="29" y="48" width="14" height="3" rx="1.5" fill="#D4AF37"/>
<text x="36" y="65" font-family="serif" font-size="7" fill="#D4AF37" text-anchor="middle" letter-spacing="3">✦ ✦ ✦</text>
</svg>
</div>
<div class="cert-achievement-text">
<h3>CERTIFIED DATA INTEGRITY INVESTIGATOR</h3>
<p>{learner} — awarded upon successful completion of all 12 investigation modules and the Final Assessment with a verified passing score.</p>
</div>
</div>
""", unsafe_allow_html=True)

# ── SVG helpers (reusable) ─────────────────────────────────

CORNER_SVG = """<svg viewBox="0 0 72 72" fill="none" xmlns="http://www.w3.org/2000/svg">
<path d="M4 68 L4 8 Q4 4 8 4 L68 4" stroke="#D4AF37" stroke-width="2.5" fill="none"/>
<path d="M4 42 L4 8 Q4 4 8 4 L42 4" stroke="#D4AF37" stroke-width="1" fill="none" opacity=".5"/>
<circle cx="4" cy="4" r="4" fill="#D4AF37"/>
<circle cx="4" cy="4" r="2" fill="#fffdf4"/>
<path d="M4 20 Q10 14 16 20 Q10 26 4 20Z" fill="#D4AF37" opacity=".7"/>
<path d="M20 4 Q14 10 20 16 Q26 10 20 4Z" fill="#D4AF37" opacity=".7"/>
</svg>"""

WATERMARK_SVG = """<svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">
<circle cx="100" cy="100" r="90" stroke="#B8860B" stroke-width="3"/>
<circle cx="100" cy="100" r="78" stroke="#B8860B" stroke-width="1"/>
<text x="100" y="88" font-family="Georgia,serif" font-size="18" font-weight="bold" fill="#B8860B" text-anchor="middle">EXCELRA</text>
<text x="100" y="108" font-family="Georgia,serif" font-size="9" fill="#B8860B" text-anchor="middle" letter-spacing="3">DATA INTEGRITY</text>
<text x="100" y="124" font-family="Georgia,serif" font-size="9" fill="#B8860B" text-anchor="middle" letter-spacing="3">VERIFIED</text>
<g opacity=".6">
<text x="100" y="60" font-family="serif" font-size="9" fill="#B8860B" text-anchor="middle">✦</text>
<text x="140" y="105" font-family="serif" font-size="9" fill="#B8860B" text-anchor="middle">✦</text>
<text x="100" y="150" font-family="serif" font-size="9" fill="#B8860B" text-anchor="middle">✦</text>
<text x="60"  y="105" font-family="serif" font-size="9" fill="#B8860B" text-anchor="middle">✦</text>
</g>
</svg>"""

SEAL_SVG = """<svg width="88" height="88" viewBox="0 0 88 88" fill="none" xmlns="http://www.w3.org/2000/svg">
<polygon points="44,3 47,34 78,22 58,46 85,58 54,56 56,87 44,60 32,87 34,56 3,58 30,46 10,22 41,34" fill="url(#sealGold)" opacity=".9"/>
<defs>
<radialGradient id="sealGold" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#F5D060"/>
<stop offset="100%" stop-color="#B8860B"/>
</radialGradient>
</defs>
<circle cx="44" cy="44" r="26" fill="#1a1a2e"/>
<circle cx="44" cy="44" r="22" fill="none" stroke="#D4AF37" stroke-width="1.2"/>
<path d="M34 44 l6 6 l14-14" stroke="#D4AF37" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
</svg>"""

QR_CANVAS_ID = "certQrCanvas"
qr_data = f"Certificate ID: {certificate_id} | Recipient: {learner} | Course: Data Integrity in the Pharmaceutical Industry | Issued: {completion_date} | Issuer: Excelra"

# ── Build the self-contained certificate document (used for BOTH the ─────
# ── inline preview and the HTML download, so there's only one source of ──
# ── truth and no markdown-vs-raw-HTML mismatch) ───────────────────────────

standalone_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Certificate of Achievement — {learner}</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700;900&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,400&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<style>
*{{box-sizing:border-box;margin:0;padding:0;}}
html,body{{background:#f0ebe0;padding:20px;font-family:'Cormorant Garamond',Georgia,serif;}}
.cert-outer{{max-width:860px;margin:0 auto;filter:drop-shadow(0 20px 48px rgba(0,0,0,0.22));}}
.cert-card{{position:relative;background:linear-gradient(160deg,#fffef9 0%,#fffdf4 45%,#fff9ef 100%);border-radius:6px;padding:60px 68px 52px;overflow:hidden;}}
.cert-card::before{{content:'';position:absolute;inset:0;border:10px solid #D4AF37;border-radius:6px;pointer-events:none;z-index:10;}}
.cert-card::after{{content:'';position:absolute;inset:16px;border:1.5px solid rgba(212,175,55,.55);border-radius:2px;pointer-events:none;z-index:10;}}
.cert-watermark{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none;z-index:1;opacity:.045;}}
.cert-watermark svg{{width:380px;height:380px;}}
.cert-corner{{position:absolute;width:72px;height:72px;z-index:11;pointer-events:none;}}
.cert-corner-tl{{top:10px;left:10px;}}
.cert-corner-tr{{top:10px;right:10px;transform:scaleX(-1);}}
.cert-corner-bl{{bottom:10px;left:10px;transform:scaleY(-1);}}
.cert-corner-br{{bottom:10px;right:10px;transform:scale(-1);}}
.cert-content{{position:relative;z-index:5;}}
.cert-issuer{{text-align:center;font-family:'Cinzel',serif;font-size:1rem;font-weight:700;color:#E91E63;letter-spacing:.18em;margin-bottom:10px;}}
.cert-divider{{display:flex;align-items:center;gap:12px;justify-content:center;margin:10px 0;}}
.cert-divider-line{{flex:1;height:1px;background:linear-gradient(90deg,transparent,#D4AF37 40%,#D4AF37 60%,transparent);max-width:180px;}}
.cert-divider-diamond{{width:8px;height:8px;background:#D4AF37;transform:rotate(45deg);flex-shrink:0;}}
.cert-title{{font-family:'Cinzel',serif;font-size:2.7rem;font-weight:900;color:#B8860B;text-align:center;letter-spacing:.12em;line-height:1.1;}}
.cert-subtitle{{font-family:'Cinzel',serif;font-size:1rem;font-weight:400;color:#7a6a3a;text-align:center;letter-spacing:.35em;margin:4px 0 18px;}}
.cert-presented{{font-size:1.05rem;color:#555;text-align:center;font-style:italic;margin-bottom:4px;}}
.cert-name{{font-family:'Cinzel',serif;font-size:2.4rem;font-weight:700;color:#1a1a2e;text-align:center;margin:4px 0 14px;letter-spacing:.06em;}}
.cert-body{{font-size:1rem;color:#444;text-align:center;line-height:1.7;max-width:540px;margin:0 auto 6px;}}
.cert-course{{font-family:'Cinzel',serif;font-size:1.2rem;font-weight:700;color:#C2185B;text-align:center;margin:8px 0 4px;letter-spacing:.06em;}}
.cert-course-sub{{font-size:.9rem;color:#888;text-align:center;font-style:italic;margin-bottom:20px;}}
.cert-competencies{{display:grid;grid-template-columns:1fr 1fr;gap:3px 28px;max-width:540px;margin:0 auto 22px;font-size:.9rem;color:#333;line-height:1.7;}}
.cert-comp-item{{display:flex;align-items:baseline;gap:7px;}}
.cert-comp-check{{color:#D4AF37;font-size:.78rem;}}
.cert-ribbon{{background:linear-gradient(135deg,#b8860b 0%,#D4AF37 50%,#c9971c 100%);color:#fff;text-align:center;padding:8px 0;font-family:'Cinzel',serif;font-size:.82rem;font-weight:700;letter-spacing:.18em;border-radius:3px;margin:0 auto 26px;max-width:440px;box-shadow:0 3px 14px rgba(184,134,11,.28);}}
.cert-metrics{{display:flex;justify-content:center;gap:14px;margin-bottom:30px;flex-wrap:wrap;}}
.cert-metric-card{{background:linear-gradient(135deg,rgba(212,175,55,.1),rgba(212,175,55,.05));border:1px solid rgba(212,175,55,.45);border-radius:10px;padding:9px 18px;text-align:center;min-width:95px;}}
.cert-metric-label{{font-size:.65rem;color:#888;letter-spacing:.1em;text-transform:uppercase;font-family:'Cinzel',serif;display:block;margin-bottom:3px;}}
.cert-metric-value{{font-family:'Cinzel',serif;font-size:1.2rem;font-weight:700;color:#B8860B;}}
.cert-bottom{{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;margin-top:8px;}}
.cert-signatures{{display:flex;gap:36px;flex:1;}}
.cert-sig{{text-align:center;flex:1;max-width:180px;}}
.cert-sig-line{{height:1px;background:linear-gradient(90deg,transparent,#999,transparent);margin-bottom:8px;}}
.cert-sig-name{{font-family:'Cinzel',serif;font-size:.8rem;font-weight:700;color:#1a1a2e;letter-spacing:.05em;}}
.cert-sig-role{{font-size:.72rem;color:#777;font-style:italic;}}
.cert-qr-block{{text-align:center;flex-shrink:0;}}
.cert-qr-label{{font-size:.62rem;color:#aaa;letter-spacing:.08em;text-transform:uppercase;font-family:'Cinzel',serif;margin-top:5px;}}
.cert-verified{{display:flex;align-items:center;justify-content:center;gap:6px;color:#16a34a;font-family:'Cinzel',serif;font-size:.78rem;font-weight:700;letter-spacing:.12em;margin:18px 0 8px;}}
.cert-id{{text-align:center;font-family:'Courier New',monospace;font-size:.75rem;color:#bbb;letter-spacing:.14em;margin-top:4px;}}
@media print{{body{{background:#fff;padding:0;}} .cert-outer{{filter:none;}}}}
</style>
</head>
<body>
<div class="cert-outer"><div class="cert-card">
<div class="cert-watermark">{WATERMARK_SVG}</div>
<div class="cert-corner cert-corner-tl">{CORNER_SVG}</div>
<div class="cert-corner cert-corner-tr">{CORNER_SVG}</div>
<div class="cert-corner cert-corner-bl">{CORNER_SVG}</div>
<div class="cert-corner cert-corner-br">{CORNER_SVG}</div>
<div class="cert-content">
<div class="cert-issuer">✦ &nbsp; EXCELRA &nbsp; ✦</div>
<div class="cert-divider"><div class="cert-divider-line"></div><div class="cert-divider-diamond"></div><div class="cert-divider-line"></div></div>
<div class="cert-title">CERTIFICATE</div>
<div class="cert-subtitle">OF&nbsp; ACHIEVEMENT</div>
<div class="cert-divider"><div class="cert-divider-line"></div><div class="cert-divider-diamond"></div><div class="cert-divider-line"></div></div>
<div class="cert-presented">This certificate is proudly presented to</div>
<div class="cert-name">{learner}</div>
<div class="cert-body">for successfully completing the professional learning programme</div>
<div class="cert-course">Data Integrity in the Pharmaceutical Industry</div>
<div class="cert-course-sub">through the Excelra Investigation Learning Experience</div>
<div class="cert-body" style="margin-bottom:12px;">The learner has demonstrated verified competency in:</div>
<div class="cert-competencies">
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Data Integrity Principles</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> ALCOA+ Principles</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Pharmaceutical Product Lifecycle</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Stakeholder Responsibilities</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Regulatory Compliance &amp; GxP</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Computerized Systems &amp; CSV</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Technology Ecosystem in Life Sciences</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Data Integrity Challenges &amp; Risk</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Digital Transformation &amp; AI</div>
<div class="cert-comp-item"><span class="cert-comp-check">◆</span> Root Cause Analysis</div>
</div>
<div class="cert-ribbon">✦ &nbsp; COURSE SUCCESSFULLY COMPLETED &nbsp; ✦</div>
<div class="cert-metrics">
<div class="cert-metric-card"><span class="cert-metric-label">Completion Date</span><div class="cert-metric-value" style="font-size:.95rem;">{completion_date}</div></div>
<div class="cert-metric-card"><span class="cert-metric-label">Final Score</span><div class="cert-metric-value">{score}/20</div></div>
<div class="cert-metric-card"><span class="cert-metric-label">Total XP</span><div class="cert-metric-value">{xp}</div></div>
<div class="cert-metric-card"><span class="cert-metric-label">Level</span><div class="cert-metric-value">{level}</div></div>
</div>
<div class="cert-bottom">
<div class="cert-signatures">
<div class="cert-sig"><div class="cert-sig-line"></div><div class="cert-sig-name">Maya</div><div class="cert-sig-role">Chief Data Integrity Officer, Excelra</div></div>
<div class="cert-sig"><div class="cert-sig-line"></div><div class="cert-sig-name">Inspector Morgan</div><div class="cert-sig-role">Lead Compliance Inspector</div></div>
</div>
{SEAL_SVG}
<div class="cert-qr-block">
<div id="qr-container"></div>
<div class="cert-qr-label">Scan to verify</div>
</div>
</div>
<div class="cert-divider" style="margin-top:22px;"><div class="cert-divider-line"></div><div class="cert-divider-diamond"></div><div class="cert-divider-line"></div></div>
<div class="cert-verified">
<svg width="14" height="14" viewBox="0 0 14 14" fill="none"><circle cx="7" cy="7" r="6.5" fill="#16a34a"/><path d="M4 7l2 2 4-4" stroke="white" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
VERIFIED COMPLETION
</div>
<div class="cert-id">CERTIFICATE ID &nbsp;·&nbsp; {certificate_id}</div>
</div>
</div></div>
<script>
window.onload = function() {{
  try {{
    new QRCode(document.getElementById("qr-container"), {{
      text: {repr(qr_data)},
      width: 72, height: 72,
      colorDark: "#1a1a2e", colorLight: "#fffdf4",
      correctLevel: QRCode.CorrectLevel.M
    }});
  }} catch(e) {{}}
}};
</script>
</body></html>"""

# ── Render the certificate preview via components.html (raw iframe) ───────
# This avoids st.markdown's markdown-parser, which was misreading the
# heavily-indented HTML as a code block (the "showing code / ultra zoomed"
# issue) instead of rendering it as an actual certificate.
components.html(standalone_html, height=1150, scrolling=True)

# ── Download section ───────────────────────────────────────

st.markdown("<div style='height:32px'></div>", unsafe_allow_html=True)
st.subheader("⬇️ Download Your Certificate")

download_col1, download_col2 = st.columns(2)

with download_col1:
    st.download_button(
        label="📄 Download as HTML",
        data=standalone_html.encode("utf-8"),
        file_name=f"Excelra_Certificate_{certificate_id}.html",
        mime="text/html",
        use_container_width=True,
        key="download_certificate_html"
    )
    st.caption("Open in any browser, then use File → Print → Save as PDF for a print-ready copy.")

# ── Option 2: PDF via reportlab ────────────────────────────

def build_certificate_pdf() -> bytes:
    from reportlab.lib.pagesizes import landscape, A4
    from reportlab.lib.units import cm
    from reportlab.lib.colors import HexColor
    from reportlab.pdfgen import canvas as rl_canvas

    buffer = BytesIO()
    page_size = landscape(A4)
    c = rl_canvas.Canvas(buffer, pagesize=page_size)
    width, height = page_size

    gold  = HexColor("#D4AF37")
    pink  = HexColor("#E91E63")
    dark  = HexColor("#1a1a2e")
    dkgld = HexColor("#B8860B")
    gray  = HexColor("#555555")
    lgray = HexColor("#888888")

    # Outer gold border
    c.setStrokeColor(gold)
    c.setLineWidth(10)
    c.rect(0.8*cm, 0.8*cm, width-1.6*cm, height-1.6*cm)
    # Inner hairline
    c.setLineWidth(1)
    c.setStrokeColor(HexColor("#D4AF3788"))
    c.rect(1.4*cm, 1.4*cm, width-2.8*cm, height-2.8*cm)

    # Issuer
    c.setFillColor(pink)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(width/2, height-2.6*cm, "✦   EXCELRA   ✦")

    # Title
    c.setFillColor(dkgld)
    c.setFont("Helvetica-Bold", 38)
    c.drawCentredString(width/2, height-3.8*cm, "CERTIFICATE")
    c.setFont("Helvetica", 13)
    c.setFillColor(HexColor("#7a6a3a"))
    c.drawCentredString(width/2, height-4.55*cm, "O F   A C H I E V E M E N T")

    # Divider line
    c.setStrokeColor(gold)
    c.setLineWidth(0.8)
    c.line(3.5*cm, height-4.9*cm, width-3.5*cm, height-4.9*cm)

    # Presented to
    c.setFillColor(gray)
    c.setFont("Helvetica-Oblique", 12)
    c.drawCentredString(width/2, height-5.5*cm, "This certificate is proudly presented to")

    # Name
    c.setFillColor(dark)
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(width/2, height-6.6*cm, learner)

    c.setFillColor(gray)
    c.setFont("Helvetica", 11)
    c.drawCentredString(width/2, height-7.3*cm, "for successfully completing the professional learning programme")

    c.setFillColor(HexColor("#C2185B"))
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width/2, height-8.0*cm, "Data Integrity in the Pharmaceutical Industry")

    c.setFillColor(lgray)
    c.setFont("Helvetica-Oblique", 10)
    c.drawCentredString(width/2, height-8.55*cm, "through the Excelra Investigation Learning Experience")

    # Competency list
    comps = [
        "Data Integrity Principles", "ALCOA+ Principles",
        "Pharmaceutical Product Lifecycle", "Stakeholder Responsibilities",
        "Regulatory Compliance & GxP", "Computerized Systems & CSV",
        "Technology Ecosystem in Life Sciences", "Data Integrity Challenges & Risk",
        "Digital Transformation & AI", "Root Cause Analysis",
    ]
    c.setFont("Helvetica", 9.5)
    c.setFillColor(HexColor("#333333"))
    col1x = width/2 - 8.5*cm
    col2x = width/2 + 0.8*cm
    y = height - 9.3*cm
    for i, item in enumerate(comps):
        cx = col1x if i % 2 == 0 else col2x
        if i % 2 == 0 and i > 0:
            y -= 0.52*cm
        c.drawString(cx, y, f"◆  {item}")

    # Gold ribbon
    ribbon_y = y - 1.3*cm
    c.setFillColor(dkgld)
    c.roundRect(width/2-6*cm, ribbon_y-0.35*cm, 12*cm, 0.85*cm, 5, fill=1, stroke=0)
    c.setFillColor(HexColor("#FFFFFF"))
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(width/2, ribbon_y-0.1*cm, "✦   COURSE SUCCESSFULLY COMPLETED   ✦")

    # Metrics
    metrics_y = ribbon_y - 2.0*cm
    metrics = [("Completion Date", completion_date), ("Final Score", f"{score}/20"), ("Total XP", str(xp)), ("Level", str(level))]
    sp = (width-4*cm)/len(metrics)
    for i, (lbl, val) in enumerate(metrics):
        mx = 2*cm + sp*i + sp/2
        # Card bg
        c.setFillColor(HexColor("#FFF8E8"))
        c.roundRect(mx-2*cm, metrics_y-0.6*cm, 3.8*cm, 1.1*cm, 4, fill=1, stroke=0)
        c.setStrokeColor(HexColor("#D4AF3766"))
        c.setLineWidth(0.6)
        c.roundRect(mx-2*cm, metrics_y-0.6*cm, 3.8*cm, 1.1*cm, 4, fill=0, stroke=1)
        c.setFillColor(lgray)
        c.setFont("Helvetica", 7)
        c.drawCentredString(mx, metrics_y+0.3*cm, lbl.upper())
        c.setFillColor(dkgld)
        c.setFont("Helvetica-Bold", 13)
        c.drawCentredString(mx, metrics_y-0.28*cm, val)

    # Bottom: signatures
    sig_y = 3.5*cm
    c.setStrokeColor(HexColor("#999999"))
    c.setLineWidth(0.8)
    c.line(3*cm, sig_y+0.55*cm, 10*cm, sig_y+0.55*cm)
    c.line(width-10*cm, sig_y+0.55*cm, width-3*cm, sig_y+0.55*cm)
    c.setFillColor(dark)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(6.5*cm, sig_y+0.2*cm, "Maya")
    c.drawCentredString(width-6.5*cm, sig_y+0.2*cm, "Inspector Morgan")
    c.setFillColor(lgray)
    c.setFont("Helvetica-Oblique", 8.5)
    c.drawCentredString(6.5*cm, sig_y-0.2*cm, "Chief Data Integrity Officer, Excelra")
    c.drawCentredString(width-6.5*cm, sig_y-0.2*cm, "Lead Compliance Inspector")

    # Verified + ID
    c.setFillColor(HexColor("#16a34a"))
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(width/2, 2.6*cm, "✓  VERIFIED COMPLETION")
    c.setFillColor(lgray)
    c.setFont("Helvetica", 7.5)
    c.drawCentredString(width/2, 2.1*cm, f"Certificate ID  ·  {certificate_id}")

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer.getvalue()

with download_col2:
    try:
        pdf_bytes = build_certificate_pdf()
        st.download_button(
            label="🖨️ Download as PDF",
            data=pdf_bytes,
            file_name=f"Excelra_Certificate_{certificate_id}.pdf",
            mime="application/pdf",
            use_container_width=True,
            key="download_certificate_pdf"
        )
        st.caption("A print-ready PDF version of your certificate.")
    except ImportError:
        st.info(
            "PDF download requires the **reportlab** package. "
            "Run `pip install reportlab` and reload this page to enable it, "
            "or use the HTML download instead."
        )

# ── Course Transcript ──────────────────────────────────────

st.divider()
st.subheader("📋 Course Transcript")

transcript = [
    ("Module 1",  "Introduction",                    "✅ Completed"),
    ("Module 2",  "Business Overview",               "✅ Completed"),
    ("Module 3",  "End-to-End Process",              "✅ Completed"),
    ("Module 4",  "Key Terminologies",               "✅ Completed"),
    ("Module 5",  "Stakeholders",                    "✅ Completed"),
    ("Module 6",  "Data Landscape",                  "✅ Completed"),
    ("Module 7",  "Industry Standards",              "✅ Completed"),
    ("Module 8",  "Technology Ecosystem",            "✅ Completed"),
    ("Module 9",  "Industry Challenges",             "✅ Completed"),
    ("Module 10", "Digital Transformation & AI",     "✅ Completed"),
    ("Module 11", "Root Cause Analysis",             "✅ Completed"),
    ("Module 12", "Final Client Assessment",         "✅ Completed"),
]

st.markdown("""
<div style="max-width:700px;margin:0 auto;">
</div>
""", unsafe_allow_html=True)

for module, topic, status in transcript:
    col1, col2, col3 = st.columns([2, 5, 2])
    with col1:
        st.markdown(
            f'<div style="font-family:\'Cinzel\',serif;font-size:.78rem;'
            f'color:#B8860B;font-weight:700;padding:6px 0;">{module}</div>',
            unsafe_allow_html=True
        )
    with col2:
        st.write(topic)
    with col3:
        st.success(status) 