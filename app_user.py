# app_user.py
import streamlit as st
import pandas as pd
from datetime import datetime, timezone
import os

from llm_utils import generate_user_response, generate_summary, generate_recommended_action

DATA_PATH = os.path.join("data", "reviews.csv")

# ---------- Page config ----------
st.set_page_config(
    page_title="Fynd Feedback Portal",
    page_icon="⭐",
    layout="centered"
)

# ---------- Global CSS ----------
st.markdown(
    """
    <style>
        .main {
            background: radial-gradient(circle at top left, #eef2ff 0, #f9fafb 45%, #f9fafb 100%);
        }
        .app-shell {
            max-width: 780px;
            margin: 0 auto;
            padding: 2.2rem 1.2rem 2.5rem 1.2rem;
        }
        .brand-pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 3px 10px;
            border-radius: 999px;
            background: rgba(79, 70, 229, 0.08);
            border: 1px solid rgba(79, 70, 229, 0.18);
            font-size: 0.78rem;
            font-weight: 600;
            color: #4f46e5;
            text-transform: uppercase;
            letter-spacing: 0.16em;
        }
        .brand-dot {
            width: 7px;
            height: 7px;
            border-radius: 999px;
            background: #22c55e;
        }
        .hero-title {
            font-size: 2rem;
            font-weight: 700;
            color: #0f172a;
            margin-top: 1rem;
            margin-bottom: 0.25rem;
        }
        .hero-subtitle {
            font-size: 0.98rem;
            color: #6b7280;
            max-width: 500px;
            line-height: 1.5;
            margin-bottom: 1.4rem;
        }
        .card {
            background: #ffffff;
            border-radius: 18px;
            padding: 22px 22px 18px 22px;
            box-shadow: 0 26px 60px rgba(15, 23, 42, 0.09);
            border: 1px solid #e5e7eb;
        }
        .field-label {
            font-size: 0.82rem;
            font-weight: 600;
            color: #4b5563;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.25rem;
        }
        .helper-text {
            font-size: 0.8rem;
            color: #9ca3af;
            margin-bottom: 0.5rem;
        }
        .star-row {
            display: flex;
            gap: 8px;
            margin-bottom: 0.4rem;
        }
        .star-pill {
            flex: 1;
            padding: 8px 10px;
            border-radius: 999px;
            border: 1px solid #e5e7eb;
            background: #f9fafb;
            font-size: 0.82rem;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 6px;
            color: #4b5563;
            cursor: pointer;
        }
        .star-pill-active {
            border-color: #4f46e5;
            background: #eef2ff;
            color: #312e81;
            font-weight: 600;
        }
        .stRadio > label {
            display: none;
        }
        .stTextArea textarea {
            border-radius: 14px;
            border: 1px solid #e5e7eb;
            font-size: 0.92rem;
        }
        .stTextArea textarea:focus {
            border-color: #4f46e5 !important;
            box-shadow: 0 0 0 1px rgba(79, 70, 229, 0.3);
        }
        .stButton > button {
            border-radius: 999px;
            border: 1px solid #4f46e5;
            background: linear-gradient(135deg, #6366f1, #4f46e5);
            color: white;
            font-weight: 600;
            font-size: 0.92rem;
            padding-top: 0.45rem;
            padding-bottom: 0.45rem;
        }
        .stButton > button:hover {
            background: linear-gradient(135deg, #4f46e5, #4338ca);
        }
        .success-banner {
            display: flex;
            align-items: center;
            gap: 8px;
            margin-top: 1rem;
            font-size: 0.86rem;
            color: #16a34a;
        }
        .success-dot {
            width: 8px;
            height: 8px;
            border-radius: 999px;
            background-color: #22c55e;
        }
        .ai-response-title {
            font-size: 0.9rem;
            font-weight: 600;
            color: #111827;
            margin-top: 1.15rem;
            margin-bottom: 0.25rem;
        }
        .ai-response-box {
            background: #f9fafb;
            border-radius: 14px;
            padding: 14px 14px;
            border: 1px solid #e5e7eb;
            font-size: 0.92rem;
            color: #374151;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Layout ----------
st.markdown('<div class="app-shell">', unsafe_allow_html=True)

st.markdown(
    """
    <div class="brand-pill">
        <div class="brand-dot"></div>
        FYND FEEDBACK
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown('<div class="hero-title">Tell us how we did</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="hero-subtitle">
        Share a quick rating and a short note. It takes less than a minute, 
        and it directly shapes how we improve your experience.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="card">', unsafe_allow_html=True)

# --- Rating field ---
st.markdown('<div class="field-label">Overall rating</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="helper-text">How would you rate your recent experience with us?</div>',
    unsafe_allow_html=True
)

star_labels = {
    1: "⭐☆☆☆☆ · Very poor",
    2: "⭐⭐☆☆☆ · Needs work",
    3: "⭐⭐⭐☆☆ · Okay",
    4: "⭐⭐⭐⭐☆ · Good",
    5: "⭐⭐⭐⭐⭐ · Excellent",
}

rating = st.radio(
    "Rating",
    options=list(star_labels.keys()),
    index=4,
    label_visibility="collapsed",
)

# Custom star pills row (visual-only)
pill_row_html = '<div class="star-row">'
for value, label in star_labels.items():
    classes = "star-pill"
    if value == rating:
        classes += " star-pill-active"
    pill_row_html += f'<div class="{classes}">{label}</div>'
pill_row_html += "</div>"

st.markdown(pill_row_html, unsafe_allow_html=True)

# --- Review field ---
st.markdown('<div class="field-label" style="margin-top: 1rem;">Your review</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="helper-text">A couple of sentences about what worked well, and what we could do better.</div>',
    unsafe_allow_html=True
)

review_text = st.text_area(
    "Your review",
    placeholder="Example: The app is smooth and fast, but I’d love clearer error messages when something goes wrong.",
    height=130,
    label_visibility="collapsed",
)

# --- Submit button ---
col_left, col_mid, col_right = st.columns([1, 2, 1])
with col_mid:
    submit = st.button("Submit feedback", use_container_width=True)

if submit:
    if not review_text.strip():
        st.error("Please add a short review before submitting.")
    else:
        with st.spinner("Analyzing your feedback..."):
            ai_response = generate_user_response(rating, review_text)
            ai_summary = generate_summary(review_text)
            ai_action = generate_recommended_action(rating, review_text)

        new_row = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "rating": rating,
            "review_text": review_text,
            "ai_response": ai_response,
            "ai_summary": ai_summary,
            "ai_recommended_action": ai_action,
        }

        if os.path.exists(DATA_PATH):
            df = pd.read_csv(DATA_PATH)
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        else:
            df = pd.DataFrame([new_row])

        df.to_csv(DATA_PATH, index=False)

        st.markdown(
            """
            <div class="success-banner">
                <div class="success-dot"></div>
                <div>Thank you — your feedback has been recorded.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown('<div class="ai-response-title">Our AI response</div>', unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="ai-response-box">
                {ai_response}
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown('</div>', unsafe_allow_html=True)  # card
st.markdown('</div>', unsafe_allow_html=True)  # app-shell
