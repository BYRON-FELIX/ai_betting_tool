import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load model
model = joblib.load("match_predictor_model.pkl")

# Page config
st.set_page_config(page_title="SMART STAKE AI", layout="wide")

# 🔥 Inject Dark Techy Theme CSS
st.markdown("""
    <style>
    html, body, [class*="css"]  {
        background-color: #0f1117;
        color: #f1f1f1;
        font-family: 'Segoe UI', sans-serif;
    }

    h1, h2, h3 {
        color: #00ffe5;
    }

    .title-text {
        font-size: 40px;
        font-weight: bold;
        color: #00ffe5;
        text-align: center;
        letter-spacing: 1px;
    }

    .card {
        background-color: #1c1f26;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 0 15px #00ffe550;
    }

    .footer {
        text-align: center;
        font-size: 13px;
        color: #888;
        margin-top: 30px;
        padding-top: 10px;
        border-top: 1px solid #333;
    }

    .stButton > button {
        background-color: #00ffe5;
        color: black;
        font-weight: bold;
        border-radius: 10px;
        transition: 0.3s;
        border: none;
        padding: 0.5em 1.2em;
    }

    .stButton > button:hover {
        background-color: #00d1ba;
        color: black;
        transform: scale(1.05);
    }

    .bubble {
        padding: 10px 15px;
        margin-bottom: 10px;
        border-radius: 10px;
        max-width: 100%;
    }

    .user {
        background-color: #00ffe540;
        align-self: flex-end;
        text-align: right;
    }

    .bot {
        background-color: #2a2d36;
        align-self: flex-start;
        text-align: left;
    }
    </style>
""", unsafe_allow_html=True)

# 🌟 App Title
st.markdown('<div class="title-text">🤖 SMART STAKE AI</div>', unsafe_allow_html=True)
st.markdown("### Your AI-Powered Match Result Assistant")

# 🔁 Two Columns: Predictor | Chat
col1, col2 = st.columns(2)

# 🎯 Predictor Panel
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Match Predictor")

    home_form = st.slider("Home Team Form (last 5 games)", 0, 15, 9)
    away_form = st.slider("Away Team Form (last 5 games)", 0, 15, 8)
    home_avg_goals = st.slider("Home Avg Goals", 0.0, 5.0, 1.7, 0.1)
    away_avg_goals = st.slider("Away Avg Goals", 0.0, 5.0, 1.3, 0.1)

    input_df = pd.DataFrame([{
        "home_form": home_form,
        "away_form": away_form,
        "home_avg_goals": home_avg_goals,
        "away_avg_goals": away_avg_goals,
        "is_home_game": 1
    }])

    if st.button("🚀 Predict Outcome"):
        prediction = model.predict(input_df)[0]
        result_map = {0: "🏠 Home Win", 1: "🤝 Draw", 2: "🛫 Away Win"}
        st.success(f"**Predicted Outcome:** {result_map[prediction]}")

    st.markdown('</div>', unsafe_allow_html=True)

# 💬 Chat Assistant Panel
with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💬 AI Assistant")

    user_query = st.text_input("Ask me about stats, predictions, or form:")

    if st.button("🧠 Ask SMART STAKE AI"):
        if user_query:
            st.markdown(f'<div class="bubble user">{user_query}</div>', unsafe_allow_html=True)
            # Simple logic for now
            if "form" in user_query.lower():
                st.markdown(f'<div class="bubble bot">Home form is strong (last 5: 9 pts), Away slightly weaker (8 pts).</div>', unsafe_allow_html=True)
            elif "score" in user_query.lower():
                st.markdown(f'<div class="bubble bot">Expected goals: Home 1.7 vs Away 1.3</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="bubble bot">I’m still learning to respond better! 🔍</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown('<div class="footer">© 2025 SMART STAKE AI | Built by Byron Felix</div>', unsafe_allow_html=True)
