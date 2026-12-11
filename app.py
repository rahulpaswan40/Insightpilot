import streamlit as st
import pandas as pd
import plotly.express as px
from html import escape

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="InsightPilot | Business Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #090e1b;
    --surface: #111a2c;
    --surface2: #17233a;
    --border: #293854;
    --text: #f4f6ff;
    --muted: #9aa9c2;
    --purple: #a18bff;
    --cyan: #55d6d0;
}

.stApp {
    background:
        radial-gradient(ellipse at 85% 0%, rgba(91,65,180,.19), transparent 34%),
        var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding: 1.7rem 2.2rem 3rem;
}

[data-testid="stSidebar"] {
    background: #0c1424;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] * {
    color: #e9edff;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -.8px;
    color: white;
}

.brand span {
    color: var(--purple);
}

.brand-sub {
    color: #a99aff;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 3px;
}

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(112deg, #171e3b 0%, #292052 58%, #38266b 100%);
    border: 1px solid #51468c;
    border-radius: 20px;
    padding: 32px 36px;
    margin-bottom: 28px;
}

.hero:after {
    content: "";
    position: absolute;
    width: 220px;
    height: 220px;
    right: -65px;
    top: -100px;
    border-radius: 50%;
    background: rgba(172,146,255,.13);
    filter: blur(3px);
}

.eyebrow {
    color: #b8aaff;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(27px, 3vw, 38px);
    line-height: 1.2;
    color: white;
    margin: 12px 0 10px;
    letter-spacing: -.8px;
}

.hero p {
    color: #c7cce4;
    font-size: 14px;
    line-height: 1.7;
    max-width: 680px;
    margin: 0;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: white;
    margin: 25px 0 5px;
}

.section-subtitle {
    color: var(--muted);
    font-size: 12px;
    margin-bottom: 16px;
}

.feature-card {
    background: linear-gradient(145deg, #17243c, #111a2c);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 21px;
    min-height: 155px;
}

.feature-icon {
    font-size: 25px;
    color: var(--purple);
    margin-bottom: 12px;
}

.feature-card h3 {
    font-size: 16px;
    color: white;
    margin: 0 0 8px;
}

.feature-card p {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.6;
    margin: 0;
}

.kpi-card {
    background: linear-gradient(145deg, #18243b, #111a2c);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 19px 18px;
    min-height: 125px;
}

.kpi-label {
    color: #aab7ce;
    font-size: 12px;
    font-weight: 600;
}

.kpi-value {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(20px, 2vw, 27px);
    font-weight: 700;
    margin-top: 13px;
    overflow-wrap: anywhere;
}

.kpi-note {
    color: #8292ad;
    font-size: 10px;
    margin-top: 5px;
}

.panel {
    background: #131e32;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 19px;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #7865ed, #9d87ff);
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
    min-height: 42px;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    color: white;
    border: 1px solid #c0b2ff;
}

.stTextInput input,
.stTextArea textarea {
    background: #101a2c;
    color: white;
    border: 1px solid #34425e;
    border-radius: 10px;
}

div[data-baseweb="select"] > div {
    background: #101a2c;
    border-color: #34425e;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
}

[data-testid="stMetric"] {
    background: #131e32;
    border: 1px solid var(--border);
    padding: 14px;
    border-radius: 13px;
}

[data-testid="stMetricLabel"] {
    color: #aab7ce;
}

[data-testid="stMetricValue"] {
    color: white;
}

hr {
    border-color: var(--border);
}

[data-testid="stFileUploader"] {
    background: #121d31;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 10px;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: #7787a2;
    font-size: 11px;
    padding: 20px 0 5px;
    line-height: 1.8;
}

@media (max-width: 700px) {
    .block-container {
        padding: 1rem 1rem 2rem;
    }
    .hero {
        padding: 24px 20px;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# HELPERS
# =========================================================

def normalize_columns(data):
    data = data.copy()
    data.columns = (
        data.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )
    return data


def money(value):
    return f"${value:,.2f}"


def section(title, subtitle=None):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )
    if subtitle:
        st.markdown(
            f'<div class="section-subtitle">{subtitle}</div>',
            unsafe_allow_html=True
        )


def metric_card(label, value, note, icon):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{icon} &nbsp; {label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def chart_style(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#dce3f5",
            family="DM Sans"
        ),
        margin=dict(l=12, r=12, t=55, b=12),
        height=height,
        legend_title_text=""
    )
    fig.update_xaxes(
        gridcolor="rgba(150,165,195,.12)",
        zerolinecolor="rgba(150,165,195,.15)"
    )
    fig.update_yaxes(
        gridcolor="rgba(150,165,195,.12)",
        zerolinecolor="rgba(150,165,195,.15)"
    )
    return fig


def local_answer(question, data):
    """Basic data-grounded answers when no external AI agent is configured."""
    q = question.lower()

    if any(word in q for word in ["highest sales", "top category", "best category"]):
        if "category" in data.columns:
            result = data.groupby("category")["sales"].sum().sort_values(ascending=False)
            return (
                f"**{result.index[0]}** has the highest revenue "
                f"with **{money(result.iloc[0])}**."
            )

    if any(word in q for word in ["most profit", "highest profit", "profitable category"]):
        if "category" in data.columns:
            result = data.groupby("category")["profit"].sum().sort_values(ascending=False)
            return (
                f"**{result.index[0]}** generated the highest profit "
                f"with **{money(result.iloc[0])}**."
            )

    if "region" in q and "sales" in q:
        if "region" in data.columns:
            result = data.groupby("region")["sales"].sum().sort_values(ascending=False)
            return (
                f"The highest-revenue region is **{result.index[0]}**, "
                f"with **{money(result.iloc[0])}** in sales."
            )

    if any(word in q for word in ["total sales", "total revenue", "revenue"]):
        return f"Total revenue in the selected data is **{money(data['sales'].sum())}**."

    if "profit" in q:
        return f"Total profit in the selected data is **{money(data['profit'].sum())}**."

    if "order" in q:
        return f"The selected data contains **{data['order_id'].nunique():,} unique orders**."

    return (
        "I can currently answer questions about total revenue, total profit, "
        "orders, top category and regional sales. For broader natural-language "
        "analysis, configure the LangGraph AI agent."
    )


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown(
        '<div class="brand">✦ Insight<span>Pilot</span></div>'
        '<div class="brand-sub">BUSINESS INTELLIGENCE STUDIO</div>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "Sales Intelligence",
            "Data Explorer",
            "AI Analyst"
        ],
        label_visibility="visible"
    )

    st.divider()
    st.markdown("### Your Dataset")

    uploaded_file = st.file_uploader(
        "Upload your Superstore CSV",
        type=["csv"],
        help="Upload a CSV containing sales, profit and order_id columns."
    )

    st.caption("CSV · UTF-8 / Latin-1 supported")

    st.divider()
    st.markdown("### Workspace Status")
    st.success("Workspace active")
    st.caption("InsightPilot · Version 1.0")


# =========================================================
# HERO
# =========================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">BUSINESS INTELLIGENCE · DATA ANALYTICS</div>
    <h1>See the story behind your data.</h1>
    <p>
        Explore business performance, uncover meaningful patterns
        and transform raw sales data into clear, actionable insights.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# EMPTY STATE
# =========================================================

if uploaded_file is None:
    section(
        "Welcome to your workspace",
        "Everything you need to explore your business performance."
    )

    c1, c2, c3 = st.columns(3, gap="medium")

    features = [
        ("◈", "Business Overview",
         "Monitor revenue, profit, orders and key performance indicators."),
        ("⌕", "Smart Analysis",
         "Explore category performance, regional sales and monthly trends."),
        ("✧", "AI Analyst",
         "Ask questions about your dataset and discover useful insights.")
    ]

    for col, item in zip([c1, c2, c3], features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{item[0]}</div>
                <h3>{item[1]}</h3>
                <p>{item[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.info("Upload your Superstore CSV using the sidebar to begin your analysis.")

    st.markdown("""
    <div class="footer">
        ✦ INSIGHTPILOT · BUSINESS INTELLIGENCE STUDIO<br>
        Turning business data into better decisions.
    </div>
    """, unsafe_allow_html=True)

    st.stop()


# =========================================================
# LOAD DATA
# =========================================================

try:
    uploaded_file.seek(0)
    try:
        df = pd.read_csv(uploaded_file, encoding="utf-8-sig")
    except UnicodeDecodeError:
        uploaded_file.seek(0)
        df = pd.read_csv(uploaded_file, encoding="latin1")

    df = normalize_columns(df)
    df = df.dropna(how="all").copy()

except Exception as error:
    st.error(f"Unable to read the CSV file: {error}")
    st.stop()


# =========================================================
# VALIDATION
# =========================================================

required_columns = ["sales", "profit", "order_id"]
missing_columns = [c for c in required_columns if c not in df.columns]

if missing_columns:
    st.error("Required columns are missing: " + ", ".join(missing_columns))
    st.write("Available columns:", df.columns.tolist())
    st.stop()

for column in ["sales", "profit", "quantity", "discount"]:
    if column in df.columns:
        df[column] = pd.to_numeric(
            df[column].astype(str).str.replace(",", "", regex=False),
            errors="coerce"
        )

for column in ["order_date", "ship_date"]:
    if column in df.columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

df = df.dropna(subset=["sales", "profit", "order_id"]).copy()

if df.empty:
    st.error("No valid sales records were found in this dataset.")
    st.stop()


# =========================================================
# ORIGINAL DATASET SUMMARY
# =========================================================

original_records = len(df)
original_revenue = df["sales"].sum()
original_profit = df["profit"].sum()
original_orders = df["order_id"].nunique()


# =========================================================
# FILTERS
# =========================================================

section("Refine your view", "Use the filters to focus on a specific part of the business.")

filtered_df = df.copy()
f1, f2, f3 = st.columns(3)

with f1:
    if "region" in df.columns:
        regions = sorted(df["region"].dropna().astype(str).unique())
        selected_region = st.selectbox("Region", ["All Regions"] + regions)
        if selected_region != "All Regions":
            filtered_df = filtered_df[
                filtered_df["region"].astype(str) == selected_region
            ]

with f2:
    if "category" in df.columns:
        categories = sorted(df["category"].dropna().astype(str).unique())
        selected_category = st.selectbox("Category", ["All Categories"] + categories)
        if selected_category != "All Categories":
            filtered_df = filtered_df[
                filtered_df["category"].astype(str) == selected_category
            ]

with f3:
    if "order_date" in df.columns:
        valid_dates = df["order_date"].dropna()
        if not valid_dates.empty:
            min_date = valid_dates.min().date()
            max_date = valid_dates.max().date()

            date_range = st.date_input(
                "Order date range",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date
            )

            if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
                start_date, end_date = date_range
                filtered_df = filtered_df[
                    filtered_df["order_date"].dt.date.between(start_date, end_date)
                ]


# =========================================================
# FILTERED KPIs
# =========================================================

revenue = filtered_df["sales"].sum()
profit = filtered_df["profit"].sum()
orders = filtered_df["order_id"].nunique()
records = len(filtered_df)

margin = (profit / revenue * 100) if revenue != 0 else 0

section("Business Performance", "Key indicators based on your current filters.")

k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    metric_card("Total Revenue", money(revenue), f"{records:,} records analysed", "↗")

with k2:
    metric_card("Net Profit", money(profit), "Total profit in selected data", "◈")

with k3:
    metric_card("Total Orders", f"{orders:,}", "Unique order IDs", "▣")

with k4:
    metric_card("Profit Margin", f"{margin:.2f}%", "Profit as a share of revenue", "◎")

with st.expander("Dataset verification and original totals"):
    v1, v2, v3, v4 = st.columns(4)
    v1.metric("Original Records", f"{original_records:,}")
    v2.metric("Original Revenue", money(original_revenue))
    v3.metric("Original Profit", money(original_profit))
    v4.metric("Original Orders", f"{original_orders:,}")
    st.caption("These totals are calculated before dashboard filters are applied.")


# =========================================================
# OVERVIEW
# =========================================================

if page == "Overview":

    left, right = st.columns([1.45, 1], gap="large")

    with left:
        section("Revenue Performance", "How revenue changes over time.")

        if "order_date" in filtered_df.columns:
            trend = filtered_df.dropna(subset=["order_date"]).copy()
            trend["month"] = trend["order_date"].dt.to_period("M").astype(str)

            monthly = (
                trend.groupby("month", as_index=False)["sales"]
                .sum()
                .sort_values("month")
            )

            if not monthly.empty:
                fig = px.area(
                    monthly,
                    x="month",
                    y="sales",
                    markers=True,
                    title="Monthly Revenue Trend"
                )
                fig.update_traces(
                    line_color="#a18bff",
                    fillcolor="rgba(161,139,255,.16)",
                    line_width=3
                )
                fig.update_layout(xaxis_title=None, yaxis_title="Revenue")
                st.plotly_chart(chart_style(fig), width="stretch")
            else:
                st.info("No valid order dates are available.")
        else:
            st.info("The dataset does not contain an Order Date column.")

    with right:
        section("Revenue Mix", "Contribution from each product category.")

        if "category" in filtered_df.columns:
            category_mix = (
                filtered_df.groupby("category", as_index=False)["sales"].sum()
            )

            fig = px.pie(
                category_mix,
                names="category",
                values="sales",
                hole=.66,
                title="Category Contribution"
            )
            fig.update_traces(
                marker=dict(colors=["#8975f5", "#42c7c7", "#ef7187", "#e5b65d"]),
                textinfo="percent"
            )
            st.plotly_chart(chart_style(fig), width="stretch")
        else:
            st.info("Category column is not available.")

    left, right = st.columns(2, gap="large")

    with left:
        section("Category Performance", "Revenue and profit by category.")

        if "category" in filtered_df.columns:
            category_data = (
                filtered_df.groupby("category", as_index=False)
                .agg(Revenue=("sales", "sum"), Profit=("profit", "sum"))
                .sort_values("Revenue")
            )

            fig = px.bar(
                category_data,
                x="Revenue",
                y="category",
                orientation="h",
                color="Profit",
                color_continuous_scale=["#e97891", "#8975f5", "#43c9c4"],
                title="Revenue and Profit by Category"
            )
            fig.update_layout(xaxis_title="Revenue", yaxis_title=None)
            st.plotly_chart(chart_style(fig), width="stretch")

    with right:
        section("Regional Performance", "Compare revenue across regions.")

        if "region" in filtered_df.columns:
            region_data = (
                filtered_df.groupby("region", as_index=False)
                .agg(
                    Revenue=("sales", "sum"),
                    Profit=("profit", "sum"),
                    Orders=("order_id", "nunique")
                )
                .sort_values("Revenue", ascending=False)
            )

            fig = px.bar(
                region_data,
                x="region",
                y="Revenue",
                color="region",
                text_auto=".2s",
                title="Revenue by Region"
            )
            fig.update_layout(
                xaxis_title=None,
                yaxis_title="Revenue",
                showlegend=False
            )
            st.plotly_chart(chart_style(fig), width="stretch")

            st.dataframe(region_data, width="stretch", hide_index=True)

    if "product_name" in filtered_df.columns:
        section("Top Performing Products", "Top 10 products ranked by revenue.")

        top_products = (
            filtered_df.groupby("product_name", as_index=False)
            .agg(Revenue=("sales", "sum"), Profit=("profit", "sum"))
            .sort_values("Revenue", ascending=False)
            .head(10)
            .sort_values("Revenue")
        )

        fig = px.bar(
            top_products,
            x="Revenue",
            y="product_name",
            orientation="h",
            color="Profit",
            color_continuous_scale=["#e97891", "#8975f5", "#43c9c4"]
        )
        fig.update_layout(yaxis_title=None)
        st.plotly_chart(chart_style(fig, 430), width="stretch")


# =========================================================
# SALES INTELLIGENCE
# =========================================================

elif page == "Sales Intelligence":

    section("Sales Intelligence", "Explore the factors influencing business performance.")

    if "sub_category" in filtered_df.columns:
        section("Sub-category Analysis", "Revenue and profit across product sub-categories.")

        sub_data = (
            filtered_df.groupby("sub_category", as_index=False)
            .agg(Revenue=("sales", "sum"), Profit=("profit", "sum"))
            .sort_values("Revenue")
        )

        fig = px.bar(
            sub_data,
            x="Revenue",
            y="sub_category",
            orientation="h",
            color="Profit",
            color_continuous_scale=["#e97891", "#8975f5", "#43c9c4"]
        )
        fig.update_layout(yaxis_title=None)
        st.plotly_chart(chart_style(fig, 520), width="stretch")

    if "segment" in filtered_df.columns:
        section("Customer Segment Analysis", "Compare revenue and profit by customer segment.")

        segment_data = (
            filtered_df.groupby("segment", as_index=False)
            .agg(
                Revenue=("sales", "sum"),
                Profit=("profit", "sum"),
                Orders=("order_id", "nunique")
            )
            .sort_values("Revenue", ascending=False)
        )
        st.dataframe(segment_data, width="stretch", hide_index=True)

    if "discount" in filtered_df.columns:
        section("Discount Analysis", "Understand how discount levels relate to profit.")

        discount_data = (
            filtered_df.groupby("discount", as_index=False)
            .agg(Revenue=("sales", "sum"), Profit=("profit", "sum"))
            .sort_values("discount")
        )

        fig = px.scatter(
            discount_data,
            x="discount",
            y="Profit",
            size="Revenue",
            color="Profit",
            color_continuous_scale="Purples",
            title="Discount vs Profit"
        )
        st.plotly_chart(chart_style(fig), width="stretch")


# =========================================================
# DATA EXPLORER
# =========================================================

elif page == "Data Explorer":

    section("Data Explorer", "Inspect records and review dataset quality.")

    a, b, c = st.columns(3)
    a.metric("Records", f"{len(filtered_df):,}")
    b.metric("Columns", len(filtered_df.columns))
    c.metric("Missing Cells", f"{int(filtered_df.isnull().sum().sum()):,}")

    search_text = st.text_input(
        "Search dataset",
        placeholder="Search customer, product, city or any value..."
    )

    display_df = filtered_df.copy()

    if search_text.strip():
        mask = display_df.astype(str).apply(
            lambda col: col.str.contains(search_text, case=False, na=False)
        ).any(axis=1)
        display_df = display_df[mask]

    st.caption(f"Showing {len(display_df):,} matching records.")
    st.dataframe(display_df, width="stretch", height=420)

    section("Data Quality Report", "Missing values and completeness by column.")

    quality = pd.DataFrame({
        "Column": filtered_df.columns,
        "Missing Values": filtered_df.isnull().sum().values,
        "Missing %": (filtered_df.isnull().mean().values * 100).round(2)
    })

    st.dataframe(quality, width="stretch", hide_index=True)

    st.download_button(
        "Download Filtered Dataset",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="InsightPilot_Filtered_Data.csv",
        mime="text/csv"
    )


# =========================================================
# AI ANALYST
# =========================================================

elif page == "AI Analyst":

    section("✦ InsightPilot AI Analyst", "Ask questions and explore answers from your selected dataset.")

    st.markdown("""
    <div class="panel">
        <div class="eyebrow">YOUR DATA · YOUR QUESTIONS · CLEARER DECISIONS</div>
        <h3 style="color:white;margin:10px 0">What would you like to understand?</h3>
        <p style="color:#9aa9c2;font-size:13px;margin:0">
            Ask about revenue, profit, orders, categories or regional performance.
        </p>
    </div>
    """, unsafe_allow_html=True)

    question = st.text_area(
        "Business question",
        placeholder="Example: Which category generated the highest revenue?",
        height=100
    )

    if st.button("✦ Generate Business Insight", type="primary"):

        if not question.strip():
            st.warning("Please enter a question first.")
        else:
            with st.spinner("Analysing your business data..."):
                try:
                    # Use the LangGraph agent if configured.
                    from src.agent import ask_agent
                    answer = ask_agent(question, filtered_df)

                except ImportError:
                    # Reliable local fallback; does not pretend to be an LLM.
                    answer = local_answer(question, filtered_df)

                except Exception as error:
                    st.error(f"AI agent could not complete the analysis: {error}")
                    answer = None

                if answer is not None:
                    st.markdown("### Analysis Result")
                    st.markdown(
                        f'<div class="panel">{answer}</div>',
                        unsafe_allow_html=True
                    )

    st.markdown("#### Try asking")
    examples = [
        "Which category has the highest sales?",
        "Which region has the highest sales?",
        "What is the total profit?",
        "How much revenue did the business generate?"
    ]

    for example in examples:
        if st.button(example, key=f"question_{example}"):
            st.session_state["suggested_question"] = example
            st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown("""
<div class="footer">
    ✦ INSIGHTPILOT · BUSINESS INTELLIGENCE STUDIO<br>
    Turning business data into better decisions.
</div>
""", unsafe_allow_html=True)