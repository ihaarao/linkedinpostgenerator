import streamlit as st
from post_generator import generate_post

# ------------------- PAGE CONFIG -------------------
st.set_page_config(
    page_title="LinkedIn Post Generator 💫",
    page_icon="💫",
    layout="wide"
)

# ------------------- CUSTOM CSS -------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;600;700&family=Playfair+Display:wght@600;700;800&display=swap');

body {
    background: linear-gradient(135deg, #f8e8ff 0%, #e2caff 35%, #d0b2ff 70%, #b490ff 100%);
    font-family: 'Nunito', sans-serif;
}

div[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #f8e8ff 0%, #e2caff 35%, #d0b2ff 70%, #b490ff 100%);
    font-family: 'Nunito', sans-serif;
}

h1, label, .section-title {
    color: #2a0063 !important; 
    font-family: 'Playfair Display', serif !important;
}

.section-title {
    font-size: 32px; 
    font-weight: 700;
    margin-bottom: 10px;
}

p, .stMarkdown, .stText {
    color: #2d004d;
    font-family: 'Nunito', sans-serif;
    font-size: 17px;
}

.card {
    background: rgba(255, 255, 255, 0.45);
    backdrop-filter: blur(12px);
    padding: 24px;
    border-radius: 16px;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.25);
    border: 1px solid rgba(255, 255, 255, 0.4);
    margin-top: 16px;
}

.stButton button {
    background: linear-gradient(135deg, #7e22ce, #9d4edd) !important; 
    color: white !important;
    border-radius: 12px;
    height: 52px;
    border: none;
    font-size: 18px;
    font-weight: 700;
    font-family: 'Nunito', sans-serif;
    transition: 0.3s;
}

.stButton button:hover {
    background: linear-gradient(135deg, #6d28d9, #a855f7) !important;
    transform: scale(1.04);
    box-shadow: 0 0 12px rgba(165, 55, 253, 0.6);
}

.header-box {
    text-align: center; 
    margin-bottom: 40px;
}
</style>
""", unsafe_allow_html=True)

# ------------------- HEADER -------------------
st.markdown("""
<div class="header-box">
    <h1 style="font-size:48px; font-weight:800; letter-spacing:1px;">
        LinkedIn Post Generator 💫
    </h1>
    <p style="font-size:20px; color:#3b0764; font-weight:500;">
        Craft captivating LinkedIn posts that sparkle ✨ and get attention from recruiters & employers 🎯
    </p>
</div>
""", unsafe_allow_html=True)

# ------------------- INPUT UI -------------------
topics = [
    "Productivity", "Leadership", "Career Advice", "AI", 
    "Startups", "Motivation", "Learning", "Personal Growth", "Networking"
]
lengths = ["Short", "Medium", "Long"]
languages = ["English", "Hindi", "Kannada", "French", "Spanish"]

col1, col2, col3 = st.columns(3)

with col1:
    topic = st.selectbox("📌 Select Topic", topics)

with col2:
    length = st.selectbox("📝 Select Post Length", lengths)

with col3:
    language = st.selectbox("🌐 Select Language", languages)

generate = st.button("✨ Generate Post")

# ------------------- OUTPUT -------------------
if generate:
    result = generate_post(topic, length, language)

    st.markdown(f"<div class='card'><div class='section-title'>Generated Post 👇</div>", unsafe_allow_html=True)
    st.write(result["post"])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"""
    <div class='card'>
        <div class='section-title'>🔥 Engagement Score</div>
        <p style='font-size:22px; font-weight:700; color:#4c1d95;'>{result["engagement"]}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class='card'>
        <div class='section-title'>🔗 Hashtags</div>
        <p style='font-size:18px; font-weight:500; color:#2a0063;'>{' '.join(result["hashtags"])}</p>
    </div>
    """, unsafe_allow_html=True)
