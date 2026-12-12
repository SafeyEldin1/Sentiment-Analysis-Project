import streamlit as st
from html import escape

from Src.modules import (load_data, validate_data,
                         load_model, analyzie_sentment,
                         generate_metric)

st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="chart_with_upwards_trend",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .stApp { background: #0b1120; }
    [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stMainBlockContainer"] {
        background: #0b1120;
        color: #e5e7eb;
    }
    [data-testid="stMarkdownContainer"], p, span, label, small {
        color: #cbd5e1;
    }
    [data-testid="stSidebar"] {
        background: #111827;
        border-right: 1px solid #1f2937;
    }
    [data-testid="stSidebar"] * { color: #e5e7eb; }
    [data-testid="stSidebar"] .stButton button {
        border: 1px solid #374151;
        background: #1f2937;
        color: #f1f5f9;
    }
    [data-testid="stSidebar"] .stButton button:hover {
        border-color: #60a5fa;
        color: #ffffff;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] section {
        background: #1f2937;
        border: 1px dashed #4b5563;
    }
    .block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1200px; }
    h1, h2, h3 { letter-spacing: -0.02em; }
    h1 { font-size: 2.1rem; margin-bottom: 0.15rem; }
    [data-testid="stMetric"] {
        background: #111827;
        border: 1px solid #1f2937;
        border-radius: 12px;
        padding: 18px 20px;
        box-shadow: none;
    }
    [data-testid="stMetricLabel"] { color: #94a3b8; font-weight: 600; }
    [data-testid="stMetricValue"] { color: #f8fafc; font-weight: 700; }
    [data-testid="stDataFrame"] {
        border: 1px solid #1f2937;
        border-radius: 12px;
        overflow: hidden;
        background: #111827;
    }
    [data-testid="stDataFrame"] * {
        color: #e5e7eb !important;
    }
    .eyebrow {
        color: #60a5fa;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }
    .subtitle { color: #94a3b8; margin: 0.4rem 0 1.8rem; max-width: 720px; line-height: 1.65; }
    .section-heading {
        color: #f1f5f9;
        font-size: 1.15rem;
        font-weight: 700;
        margin: 1.8rem 0 0.25rem;
    }
    .section-caption { color: #94a3b8; margin-bottom: 1rem; }
    .empty-state {
        background: #111827;
        border: 1px solid #1f2937;
        border-radius: 14px;
        padding: 22px 24px;
        margin-top: 1.5rem;
    }
    .empty-state-title { color: #f1f5f9 !important; font-weight: 700; font-size: 1rem; }
    .empty-state-copy { color: #94a3b8 !important; line-height: 1.6; margin-top: 6px; }
    .status-pill {
        display: inline-block;
        background: #102a24;
        color: #6ee7b7;
        border: 1px solid #14532d;
        border-radius: 999px;
        padding: 6px 10px;
        font-size: 0.78rem;
        font-weight: 700;
    }
    div[data-testid="stDownloadButton"] button {
        border-radius: 8px;
        border: 1px solid #374151;
        background: #111827;
        color: #e5e7eb;
    }
    .stTextInput input, .stSelectbox [data-baseweb="select"] {
        background: #111827 !important;
        color: #f8fafc !important;
        border: 1px solid #334155;
        border-radius: 8px;
    }
    .stButton button[kind="primary"] {
        background: #2563eb !important;
        color: #f1f5f9 !important;
        border: none;
        border-radius: 8px;
        font-weight: 700;
    }
    .reviews-table-wrap {
        overflow-x: auto;
        margin-top: 0.75rem;
        border: 1px solid #263244;
        border-radius: 12px;
        background: #111827;
    }
    .reviews-table {
        width: 100%;
        border-collapse: collapse;
        table-layout: fixed;
    }
    .reviews-table thead {
        background: #172033;
    }
    .reviews-table th {
        color: #94a3b8;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-align: left;
        text-transform: uppercase;
        padding: 13px 18px;
        border-bottom: 1px solid #263244;
    }
    .reviews-table th:last-child,
    .reviews-table td:last-child {
        width: 160px;
        text-align: center;
    }
    .reviews-table td {
        color: #dbe4f0;
        font-size: 0.9rem;
        line-height: 1.55;
        padding: 14px 18px;
        border-bottom: 1px solid #1f2937;
        vertical-align: middle;
        overflow-wrap: anywhere;
    }
    .reviews-table tbody tr:last-child td { border-bottom: 0; }
    .reviews-table tbody tr:hover { background: #172033; }
    .positive-badge, .negative-badge {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 88px;
        border-radius: 999px;
        padding: 6px 11px;
        font-size: 0.7rem;
        font-weight: 800;
        white-space: nowrap;
    }
    .positive-badge { background: #102a24; color: #6ee7b7 !important; border: 1px solid #14532d; }
    .negative-badge { background: #321b24; color: #fda4af !important; border: 1px solid #7f1d1d; }
    @media (max-width: 720px) {
        .reviews-table th:last-child,
        .reviews-table td:last-child { width: 120px; }
        .reviews-table th, .reviews-table td { padding: 12px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def analyze_cached(reviews):
    return analyzie_sentment(reviews)


with st.sidebar:
    st.markdown("## Sentiment Analysis")
    st.caption("Review analyzer")
    st.divider()
    st.markdown("**CSV file**")
    uploaded_file = st.file_uploader(
        "Choose a CSV",
        type=["csv"],
        help="The file must have a 'review' column.",
    )
    st.divider()
    st.caption("MODEL")
    st.code("DistilBERT · SST-2", language=None)


st.markdown('<div class="eyebrow">REVIEW ANALYSIS</div>', unsafe_allow_html=True)
st.title("Sentiment Analysis")
st.markdown(
    '<div class="subtitle">Upload reviews to see if they are positive or negative.</div>',
    unsafe_allow_html=True,
)

source_file = uploaded_file

if source_file is None:
    st.markdown(
        """
        <div class="empty-state">
            <div class="empty-state-title">Upload a CSV file to start</div>
            <div class="empty-state-copy">
                Add a <code>review</code> column. The analysis starts automatically.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    try:
        if isinstance(source_file, str):
            data = load_data(source_file)
            source_name = "sample_reviews.csv"
        else:
            data = load_data(source_file)
            source_name = source_file.name
    except ValueError as exc:
        st.error(str(exc))
        data = None
        source_name = None

    if data is None:
        st.stop()

    valid, error_message = validate_data(data)
    if not valid:
        st.error(error_message)
        st.caption("Example headers: review")
    else:
        data = data.copy()
        data["review"] = data["review"].astype("string").str.strip()
        data = data.dropna(subset=["review"])
        data = data[data["review"] != ""]

        if data.empty:
            st.warning("The dataset has no non-empty review values.")
        else:
            top_left, top_right = st.columns([3, 1])
            with top_left:
                st.markdown(
                    f'<span class="status-pill">{len(data):,} reviews loaded</span>',
                    unsafe_allow_html=True,
                )
            with top_right:
                st.caption(source_name)

            if "analysis_results" not in st.session_state:
                st.session_state.analysis_results = None
                st.session_state.analysis_source = None

            analysis_key = f"{source_name}:{len(data)}"
            if (
                st.session_state.analysis_source != analysis_key
                or st.session_state.analysis_results is None
            ):
                try:
                    load_model()
                    with st.spinner("Analyzing customer feedback..."):
                        results = analyze_cached(data["review"].tolist())
                except Exception as exc:
                    st.error(f"Unable to analyze the dataset: {exc}")
                    st.stop()

                st.session_state.analysis_results = results
                st.session_state.analysis_source = analysis_key
            else:
                results = st.session_state.analysis_results

            metrics = generate_metric(results)
            positive_count = metrics["positive_reviews"]
            negative_count = metrics["negative_reviews"]

            st.markdown(
                '<div class="section-heading">Summary</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-caption">Review totals by sentiment.</div>',
                unsafe_allow_html=True,
            )
            m1, m2, m3 = st.columns(3)
            m1.metric("Total reviews", f"{metrics['total_reviews']:,}")
            m2.metric("Positive", f"{positive_count:,}")
            m3.metric("Negative", f"{negative_count:,}")

            st.markdown(
                '<div class="section-heading">Reviews</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="section-caption">Search or filter reviews.</div>',
                unsafe_allow_html=True,
            )
            filter_col, search_col = st.columns([1, 3])
            with filter_col:
                sentiment_filter = st.selectbox(
                    "Sentiment",
                    ["All", "POSITIVE", "NEGATIVE"],
                )
            with search_col:
                search_text = st.text_input(
                    "Search reviews",
                    placeholder="Type to search...",
                )

            filtered = results.copy()
            if sentiment_filter != "All":
                filtered = filtered[
                    filtered["sentiment"] == sentiment_filter
                ]
            if search_text:
                filtered = filtered[
                    filtered["review"].str.contains(
                        search_text,
                        case=False,
                        na=False,
                    )
                ]

            st.markdown(f"**{len(filtered):,} reviews**")
            if filtered.empty:
                st.info("No matching reviews.")
            else:
                table_rows = []
                for _, row in filtered.iterrows():
                    sentiment = str(row["sentiment"]).upper()
                    badge_class = (
                        "positive-badge"
                        if sentiment == "POSITIVE"
                        else "negative-badge"
                    )
                    table_rows.append(
                        "<tr>"
                        f"<td>{escape(str(row['review']))}</td>"
                        f'<td><span class="{badge_class}">{escape(sentiment)}</span></td>'
                        "</tr>"
                    )
                reviews_table = (
                    '<div class="reviews-table-wrap"><table class="reviews-table">'
                    "<thead><tr><th>Review</th><th>Sentiment</th></tr></thead>"
                    f"<tbody>{''.join(table_rows)}</tbody></table></div>"
                )
                st.markdown(reviews_table, unsafe_allow_html=True)
