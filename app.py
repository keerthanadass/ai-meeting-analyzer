import streamlit as st
from openai import OpenAI

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="AI Meeting Analyzer", layout="wide")

# -----------------------------
# ORIGIN TEMPLATE HERO & CSS
# -----------------------------
st.markdown("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<style>
/* Prevent Streamlit headers from obscuring the top */
.block-container { padding-top: 150px !important; }
/* ORIGIN Animation Overlay */
.origin-overlay { position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: linear-gradient(135deg, #FFBF00, #FF6A00); z-index: 999999; display: flex; justify-content: center; align-items: center; animation: fadeOutOverlay 3.5s ease-in-out forwards; pointer-events: none; }
.origin-text { font-size: 8rem; font-weight: 900; font-family: 'Inter', 'Segoe UI', sans-serif; color: #ffffff; letter-spacing: 20px; animation: zoomInText 3s ease-out forwards; }
@keyframes fadeOutOverlay { 0% { opacity: 1; } 75% { opacity: 1; } 100% { opacity: 0; visibility: hidden; } }
@keyframes zoomInText { 0% { transform: scale(0.5); opacity: 0; filter: blur(10px); } 30% { transform: scale(1.05); opacity: 1; filter: blur(0px); } 70% { transform: scale(1); opacity: 1; filter: blur(0px); } 100% { transform: scale(1.1); opacity: 0; filter: blur(5px); } }
/* Global White/Amber Theme Base */
.stApp { background-color: #ffffff; background-image: radial-gradient(circle at top right, rgba(255, 191, 0, 0.08), transparent 700px), radial-gradient(circle at bottom left, rgba(255, 106, 0, 0.04), transparent 700px); }
/* Top Navigation / Watermark positioned down to be visible */
.nav-container { position: absolute; top: 40px; left: 50px; right: 50px; display: flex; justify-content: space-between; align-items: center; }
.nav-watermark { font-size: 2.2rem; font-weight: 900; font-family: 'Inter', sans-serif; color: #FF8C00; letter-spacing: 2px; display: flex; align-items: center; gap: 10px; }
.nav-watermark-icon { background: linear-gradient(135deg, #FFBF00, #FF8C00); color: white; padding: 8px; border-radius: 8px; font-size: 1.5rem; }
.nav-menu { display: flex; gap: 30px; font-family: 'Inter', sans-serif; font-weight: 600; color: #555; font-size: 0.85rem; }
.nav-join { background: linear-gradient(135deg, #FFBF00, #FF8C00); color: white; padding: 10px 26px; border-radius: 25px; font-weight: bold; font-family: 'Inter', sans-serif; font-size: 0.85rem; box-shadow: 0 4px 15px rgba(255, 140, 0, 0.25); }
/* Hero Section from Template */
.hero-container { display: flex; flex-direction: column; align-items: center; text-align: center; margin-top: 10px; }
.hero-pill { background-color: rgba(255, 140, 0, 0.1); color: #FF8C00; padding: 6px 18px; border-radius: 20px; font-size: 0.85rem; font-weight: 700; margin-bottom: 20px; }
.hero-title { font-size: 5rem; font-weight: 900; color: #222; line-height: 1.1; margin-bottom: 20px; font-family: 'Inter', sans-serif; text-transform: uppercase; }
.hero-title span { color: #FFBF00; }
.hero-desc { color: #666; max-width: 650px; font-size: 1.05rem; line-height: 1.6; margin-bottom: 40px; }
/* Stats Section from Template */
.stats-container { display: flex; justify-content: center; gap: 80px; background-color: #ffffff; border: 1px solid rgba(255, 191, 0, 0.2); border-radius: 12px; padding: 25px 60px; margin: 0 auto 50px auto; max-width: 800px; box-shadow: 0px 10px 30px rgba(255, 140, 0, 0.05); }
.stat-box { text-align: center; }
.stat-val { font-size: 2.5rem; font-weight: 900; color: #222; }
.stat-lbl { font-size: 0.75rem; font-weight: 700; color: #888; letter-spacing: 1.5px; margin-top: 5px; }

/* NATIVE STREAMLIT COMPONENT OVERRIDES (Cards behavior securely handling the layout) */
[data-testid="stFileUploader"] { background: #ffffff; border-left: 6px solid #FFBF00; padding: 25px; border-radius: 12px; box-shadow: 0px 8px 24px rgba(255,140,0,0.08); margin-bottom: 20px; }
[data-testid="column"] { background: #ffffff; border-left: 6px solid #FFBF00; padding: 25px; border-radius: 12px; box-shadow: 0px 8px 24px rgba(255,140,0,0.08); margin-bottom: 24px; font-size: 1.05rem; }
/* Style the analysis text in the columns (Ensure strong contrast for output) */
[data-testid="column"] p, [data-testid="column"] li, [data-testid="column"] span, [data-testid="column"] div[data-testid="stMarkdownContainer"] > p, [data-testid="column"] div[data-testid="stMarkdownContainer"] > ul { color: #000000 !important; font-weight: 600 !important; font-size: 1.1rem; line-height: 1.6; }
h1, h2, h3, h4, h5, h6, [data-testid="column"] h1, [data-testid="column"] h2, [data-testid="column"] h3, [data-testid="column"] h4, [data-testid="column"] strong { color: #1f2937 !important; font-weight: 900 !important; }

.stButton>button { background: linear-gradient(135deg, #FFBF00, #FF8C00) !important; color: white !important; border: none !important; padding: 12px 35px !important; border-radius: 30px !important; font-weight: 800 !important; box-shadow: 0 6px 20px rgba(255,140,0,0.3) !important; }
.fa-amber { color: #FFBF00; margin-right: 10px; }
.animated-subtitle { font-size: 1.15rem; font-weight: 700; text-align: center; background: linear-gradient(90deg, #FF6A00, #FFBF00, #FF6A00); background-size: 200% auto; -webkit-background-clip: text; color: transparent; animation: shineText 4s linear infinite; margin-bottom: 25px; font-family: 'Inter', sans-serif; letter-spacing: 0.5px; }
@keyframes shineText { to { background-position: 200% center; } }
</style>

<div class="origin-overlay">
  <div class="origin-text">ORIGIN</div>
</div>

<div class="nav-container">
    <div class="nav-watermark">
        <div class="nav-watermark-icon"><i class="fa-solid fa-chart-line"></i></div>
        ORIGIN
    </div>
    <div class="nav-join">GET STARTED</div>
</div>

<div class="hero-container">
    <div class="hero-title">RISE <span>HIGHER</span></div>
    <div class="hero-desc">You weren't made to do life alone. Find your people, grow your faith, and make an impact. Upload your file to analyze your transcript!</div>
</div>

<div class="stats-container">
    <div class="stat-box">
        <div class="stat-val">300+</div>
        <div class="stat-lbl">STUDENTS WEEKLY</div>
    </div>
    <div class="stat-box">
        <div class="stat-val">25</div>
        <div class="stat-lbl">SMALL GROUPS</div>
    </div>
    <div class="stat-box">
        <div class="stat-val">12</div>
        <div class="stat-lbl">LEADERS</div>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# NVIDIA CLIENT
# -----------------------------
client = OpenAI(
    api_key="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",
    base_url="https://integrate.api.nvidia.com/v1"
)

# -----------------------------
# UPLOAD SECTION
# -----------------------------
st.markdown("""
<div class="animated-subtitle">Turn every meeting into clear decisions, actionable tasks, and meaningful insights—instantly. ✨</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload your meeting transcript (.txt)", type=["txt"])

# -----------------------------
# PROCESSING
# -----------------------------
if uploaded_file:
    text = uploaded_file.read().decode("utf-8")
    st.success("File uploaded successfully!")

    if st.button("Analyze Meeting"):

        with st.spinner("AI is analyzing your meeting..."):

            chunks = text.split("\n")
            query = "decisions tasks viewpoints"

            def score(chunk):
                return sum(word in chunk.lower() for word in query.split())

            ranked = sorted(chunks, key=score, reverse=True)
            context = "\n".join([c for c in ranked if c.strip()][:5])

            prompt = f"""
            Extract:
            1. Decisions
            2. Tasks (with person)
            3. Viewpoints

            Transcript:
            {context}
            """

            response = client.chat.completions.create(
                model="meta/llama3-70b-instruct",
                messages=[{"role": "user", "content": prompt}]
            )

            result = response.choices[0].message.content

        # -----------------------------
        # OUTPUT SECTION (CARDS)
        # -----------------------------
        st.markdown('<h2 style="color:#111111; font-weight:900;"><i class="fa-solid fa-chart-pie fa-orange"></i> Analysis Result</h2>', unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown('<h3 style="color:#111111; font-weight:900;"><i class="fa-solid fa-check-circle fa-amber"></i> Decisions</h3>', unsafe_allow_html=True)
            st.markdown(f'<div style="background-color: white; color: black; padding: 20px; border-radius: 10px; box-shadow: 0px 4px 10px rgba(0,0,0,0.1);">{result}</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<h3 style="color:#111111; font-weight:900;"><i class="fa-solid fa-thumbtack fa-amber"></i> Tasks</h3>', unsafe_allow_html=True)
            st.markdown(f'<div style="background-color: white; color: black; padding: 20px; border-radius: 10px; box-shadow: 0px 4px 10px rgba(0,0,0,0.1);">{result}</div>', unsafe_allow_html=True)

        with col3:
            st.markdown('<h3 style="color:#111111; font-weight:900;"><i class="fa-solid fa-comments fa-amber"></i> Viewpoints</h3>', unsafe_allow_html=True)
            st.markdown(f'<div style="background-color: white; color: black; padding: 20px; border-radius: 10px; box-shadow: 0px 4px 10px rgba(0,0,0,0.1);">{result}</div>', unsafe_allow_html=True)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.markdown("Built with AI + Streamlit | Clean UI")