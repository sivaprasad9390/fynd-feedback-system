# app_admin.py
import streamlit as st
import pandas as pd
import os

DATA_PATH = os.path.join("data", "reviews.csv")

# ---------- Page config ----------
st.set_page_config(
    page_title="Fynd Feedback – Admin",
    page_icon="📊",
    layout="wide"
)

# ---------- Global CSS ----------
st.markdown(
    """
    <style>
        .main {
            background: #f4f4f5;
        }
        .admin-shell {
            max-width: 1180px;
            margin: 0 auto;
            padding: 2.1rem 1.4rem 2.6rem 1.4rem;
        }
        .admin-brand-line {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.4rem;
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
        .page-title {
            font-size: 1.7rem;
            font-weight: 700;
            color: #0f172a;
        }
        .page-subtitle {
            font-size: 0.9rem;
            color: #6b7280;
            margin-bottom: 1.3rem;
        }
        .metric-card {
            background: #ffffff;
            border-radius: 18px;
            padding: 14px 18px;
            border: 1px solid #e5e7eb;
            box-shadow: 0 18px 45px rgba(15, 23, 42, 0.06);
        }
        .metric-label {
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: .08em;
            color: #9ca3af;
            font-weight: 600;
        }
        .metric-value {
            font-size: 1.4rem;
            font-weight: 700;
            color: #111827;
            margin-top: 4px;
            margin-bottom: 2px;
        }
        .metric-subtext {
            font-size: 0.8rem;
            color: #9ca3af;
        }
        .section-title {
            font-size: 1.02rem;
            font-weight: 600;
            color: #111827;
            margin-top: 1.6rem;
            margin-bottom: 0.25rem;
        }
        .section-subtitle {
            font-size: 0.84rem;
            color: #6b7280;
            margin-bottom: 0.7rem;
        }
        .detail-card {
            background: #ffffff;
            border-radius: 16px;
            padding: 12px 14px;
            border: 1px solid #e5e7eb;
            box-shadow: 0 14px 35px rgba(15, 23, 42, 0.06);
            margin-bottom: 10px;
        }
        .detail-label {
            font-size: 0.78rem;
            color: #9ca3af;
            text-transform: uppercase;
            letter-spacing: .08em;
            margin-bottom: 3px;
        }
        .detail-text {
            font-size: 0.93rem;
            color: #111827;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.4rem;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 999px;
            padding-top: 0.35rem;
            padding-bottom: 0.35rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Header ----------
st.markdown('<div class="admin-shell">', unsafe_allow_html=True)

st.markdown(
    """
    <div class="admin-brand-line">
        <div class="brand-pill">FYND FEEDBACK · ADMIN</div>
        <div style="font-size:0.82rem; color:#9ca3af;">Live internal view · Not for customers</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="page-title">Customer feedback overview</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="page-subtitle">Track ratings, read AI summaries, and quickly scan for issues that need attention.</div>',
    unsafe_allow_html=True
)

# ---------- Load data ----------
if not os.path.exists(DATA_PATH):
    st.warning("No feedback has been recorded yet. Ask users to submit from the user portal.")
    st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

df = pd.read_csv(DATA_PATH)

if df.empty:
    st.warning("No feedback submissions yet.")
    st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

# ---------- Metrics row ----------
total_submissions = len(df)
avg_rating = round(df["rating"].mean(), 2)
min_rating = int(df["rating"].min())
max_rating = int(df["rating"].max())
positive_share = (df[df["rating"] >= 4].shape[0] / total_submissions) * 100
latest_ts = df["timestamp"].iloc[-1]

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<div class="metric-label">Total submissions</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-value">{total_submissions}</div>', unsafe_allow_html=True)
    st.markdown('<div class="metric-subtext">All-time records</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with m2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<div class="metric-label">Average rating</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-value">{avg_rating} / 5</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-subtext">Range: {min_rating} – {max_rating}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with m3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<div class="metric-label">Positive feedback</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-value">{positive_share:.1f}%</div>', unsafe_allow_html=True)
    st.markdown('<div class="metric-subtext">Ratings ≥ 4 stars</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with m4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<div class="metric-label">Last submission</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-value">🕒</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-subtext">{latest_ts}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- Tabs ----------
tab_overview, tab_table, tab_detail = st.tabs(
    ["📈 Overview", "📋 All feedback", "🔍 Single submission"]
)

with tab_overview:
    st.markdown('<div class="section-title">Rating distribution</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">See how users are rating their overall experience.</div>',
        unsafe_allow_html=True
    )
    rating_counts = df["rating"].value_counts().sort_index()
    st.bar_chart(rating_counts)

with tab_table:
    st.markdown('<div class="section-title">All feedback</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Filter by rating and scan AI summaries & recommended actions.</div>',
        unsafe_allow_html=True
    )

    colf1, colf2 = st.columns([1, 1])
    with colf1:
        min_rating = int(df["rating"].min())
        max_rating = int(df["rating"].max())
        min_rating_filter = st.slider(
            "Minimum rating",
            min_value=min_rating,
            max_value=max_rating,
            value=min_rating,
            step=1,
        )
    with colf2:
        show_latest_first = st.toggle("Show latest first", value=True)

    table_df = df[df["rating"] >= min_rating_filter].copy()
    if show_latest_first:
        table_df = table_df.iloc[::-1]

    st.dataframe(
        table_df[["timestamp", "rating", "review_text", "ai_summary", "ai_recommended_action"]],
        use_container_width=True,
        hide_index=True,
    )

with tab_detail:
    st.markdown('<div class="section-title">Inspect individual submission</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Drill into one review with full AI context and user-facing reply.</div>',
        unsafe_allow_html=True
    )

    default_idx = len(df) - 1
    selected_idx = st.number_input(
        "Row index (0 is oldest)",
        min_value=0,
        max_value=len(df) - 1,
        value=default_idx,
        step=1,
    )
    row = df.iloc[selected_idx]

    c1, c2 = st.columns([2, 3])

    with c1:
        st.markdown('<div class="detail-card">', unsafe_allow_html=True)
        st.markdown('<div class="detail-label">Timestamp</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="detail-text">{row["timestamp"]}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="detail-card">', unsafe_allow_html=True)
        st.markdown('<div class="detail-label">Rating</div>', unsafe_allow_html=True)
        stars = "⭐" * int(row["rating"]) + "☆" * (5 - int(row["rating"]))
        st.markdown(
            f'<div class="detail-text">{stars} ({int(row["rating"])} / 5)</div>',
            unsafe_allow_html=True
        )
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="detail-card">', unsafe_allow_html=True)
        st.markdown('<div class="detail-label">User review</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="detail-text">{row["review_text"]}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="detail-card">', unsafe_allow_html=True)
        st.markdown('<div class="detail-label">AI summary</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="detail-text">{row["ai_summary"]}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="detail-card">', unsafe_allow_html=True)
        st.markdown('<div class="detail-label">AI recommended action</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="detail-text">{row["ai_recommended_action"]}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="detail-card">', unsafe_allow_html=True)
        st.markdown('<div class="detail-label">AI user-facing response</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="detail-text">{row["ai_response"]}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # admin-shell
