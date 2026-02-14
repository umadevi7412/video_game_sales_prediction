import streamlit as st
import numpy as np

# -------------------------------------------------
# Dummy Prediction Function
# -------------------------------------------------
def predict_sales(platform, genre, publisher, year, user_score, critic_score):
    prediction = (
        (user_score * 0.5) +
        (critic_score * 0.03) +
        ((2025 - year) * -0.02)
    )
    return round(max(prediction, 0.1), 2)


# -------------------------------------------------
# Dynamic Color Logic (Increase / Decrease Based)
# -------------------------------------------------
def get_dynamic_color(user_score, critic_score, year):
    
    score_avg = (user_score * 10 + critic_score) / 2
    
    if score_avg >= 75:
        return "#16A085"   # Strong Green (High values)
    elif score_avg >= 50:
        return "#F39C12"   # Orange (Medium values)
    else:
        return "#E74C3C"   # Red (Low values)


# -------------------------------------------------
# Page Configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Video Game Sales Prediction",
    page_icon="🎮",
    layout="wide"
)

# -------------------------------------------------
# Sidebar Inputs
# -------------------------------------------------
st.sidebar.header("📥 Enter Game Details")

platform = st.sidebar.selectbox(
    "🎮 Select Platform",
    ["PS4", "PS5", "Xbox One", "Xbox 360", "PC", "Nintendo Switch"]
)

genre = st.sidebar.selectbox(
    "🕹️ Select Genre",
    ["Action", "Sports", "Racing", "Role-Playing", "Shooter", "Adventure"]
)

publisher = st.sidebar.selectbox(
    "🏢 Select Publisher",
    ["EA", "Ubisoft", "Nintendo", "Sony", "Activision", "Other"]
)

year = st.sidebar.number_input(
    "📅 Release Year",
    min_value=1980,
    max_value=2025,
    value=2015
)

user_score = st.sidebar.slider(
    "⭐ User Score",
    0.0, 10.0, 7.0
)

critic_score = st.sidebar.slider(
    "📝 Critic Score",
    0, 100, 70
)

predict_button = st.sidebar.button("🚀 Predict Sales")

# -------------------------------------------------
# Apply Dynamic Background Color
# -------------------------------------------------
theme_color = get_dynamic_color(user_score, critic_score, year)

st.markdown(f"""
    <style>
    .stApp {{
        background: linear-gradient(135deg, {theme_color}30, white);
    }}
    .result-box {{
        padding: 25px;
        border-radius: 15px;
        background-color: {theme_color};
        color: white;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
        box-shadow: 0px 4px 20px rgba(0,0,0,0.2);
    }}
    </style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Main Title
# -------------------------------------------------
st.title("🎮 Video Game Sales Prediction App")
st.markdown("""
Welcome to the **Video Game Sales Prediction Web App**.  
Adjust inputs in the sidebar and see live colorful effects 🎨
""")

st.markdown("---")

# -------------------------------------------------
# Main Layout
# -------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Selected Game Details")
    st.write(f"**Platform:** {platform}")
    st.write(f"**Genre:** {genre}")
    st.write(f"**Publisher:** {publisher}")
    st.write(f"**Year:** {year}")
    st.write(f"**User Score:** {user_score}")
    st.write(f"**Critic Score:** {critic_score}")

with col2:
    st.subheader("📈 Prediction Result")

    if predict_button:
        result = predict_sales(platform, genre, publisher, year, user_score, critic_score)

        st.markdown(
            f'<div class="result-box">🎉 Predicted Global Sales: {result} Million Units</div>',
            unsafe_allow_html=True
        )

        # 🎈 Balloons Celebration Added Here
        st.balloons()

    else:
        st.info("Click 🚀 Predict Sales button to see colorful result.")

st.markdown("---")

# -------------------------------------------------
# Footer
# -------------------------------------------------
st.markdown(
    """
    <div style='text-align: center; font-size:16px;'>
        Developed with ❤️ by <b>G. UMA DEVI</b><br>
        © 2026 Video Game Sales Prediction Project
    </div>
    """,
    unsafe_allow_html=True
)
