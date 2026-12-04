
import os
import glob
import subprocess
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="SalesPulse | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 2. CUSTOM CSS
# ==========================================================


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

/* GLOBAL */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F3F5F9;
    color: #172033;
}

/* MAIN CONTENT */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* GLOBAL TEXT CONTRAST */
.stMarkdown,
.stMarkdown p,
.stMarkdown li,
.stMarkdown span,
.stMarkdown label {
    color: #263449;
}

.stCaption,
[data-testid="stCaptionContainer"] {
    color: #526178 !important;
}

small {
    color: #526178;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263247;
}

[data-testid="stSidebar"] * {
    color: #F1F5F9;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #CBD5E1;
}

[data-testid="stSidebar"] .stRadio label {
    font-size: 14px;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stMultiSelect"] label {
    color: #F1F5F9 !important;
    font-weight: 600;
}

[data-testid="stSidebar"] input {
    color: #111827 !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] {
    background: #FFFFFF;
    border-radius: 8px;
}

/* BRAND */
.brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #FFFFFF;
}

.brand-sub {
    font-size: 11px;
    color: #CBD5E1;
    letter-spacing: 1.5px;
    margin-top: 2px;
}

/* PAGE HEADINGS */
.eyebrow {
    color: #475569;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.7px;
    margin-bottom: 7px;
}

.page-title {
    color: #111827;
    font-size: 32px;
    font-weight: 800;
    letter-spacing: -1px;
    margin-bottom: 4px;
}

.page-subtitle {
    color: #475569;
    font-size: 14px;
    font-weight: 500;
    margin-bottom: 25px;
}

/* KPI CARDS */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #DCE3ED;
    border-radius: 15px;
    padding: 19px;
    min-height: 125px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.055);
}

.kpi-label {
    color: #475569;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 0.5px;
}

.kpi-value {
    color: #0F172A;
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
    letter-spacing: -0.8px;
}

.kpi-note {
    color: #526178;
    font-size: 11px;
    font-weight: 500;
    margin-top: 5px;
}

/* SECTION HEADINGS */
.section-heading {
    color: #172033;
    font-size: 18px;
    font-weight: 800;
    margin-top: 13px;
    margin-bottom: 3px;
}

.section-caption {
    color: #526178;
    font-size: 12px;
    font-weight: 500;
    margin-bottom: 12px;
}

/* INSIGHT CARDS */
.insight-card {
    background: #FFFFFF;
    border: 1px solid #DCE3ED;
    border-left: 4px solid #4F46E5;
    border-radius: 10px;
    padding: 15px;
    margin-bottom: 10px;
    color: #263449;
    font-size: 13px;
    line-height: 1.6;
}

.insight-card b {
    color: #111827;
}

/* STREAMLIT METRICS */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE3ED;
    border-radius: 13px;
    padding: 15px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

div[data-testid="stMetricLabel"] {
    color: #475569 !important;
}

div[data-testid="stMetricLabel"] * {
    color: #475569 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
    color: #111827 !important;
    font-weight: 800;
}

div[data-testid="stMetricDelta"] {
    font-weight: 600;
}

/* DATA TABLES */
[data-testid="stDataFrame"] {
    border: 1px solid #DCE3ED;
    border-radius: 10px;
    overflow: hidden;
}

/* INPUTS */
.stTextInput label,
.stSelectbox label,
.stMultiSelect label {
    color: #263449 !important;
    font-weight: 700;
}

.stTextInput input {
    color: #172033 !important;
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1;
}

/* BUTTONS */
.stButton button,
.stDownloadButton button {
    border-radius: 9px;
    font-weight: 700;
    border: 1px solid #CBD5E1;
}

.stButton button:hover,
.stDownloadButton button:hover {
    border-color: #4F46E5;
    color: #3730A3;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #526178;
    font-size: 11px;
    font-weight: 600;
    padding: 25px 0 8px;
}
</style>
""", unsafe_allow_html=True)



# ==========================================================
# 3. DATASET CONFIGURATION
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

REPO_URL = (
    "https://github.com/"
    "sanjanand06/Electronic-Sales-Data.git"
)

REPO_DIR = DATA_DIR / "Electronic-Sales-Data"

MONTH_ORDER = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]


# ==========================================================
# 4. LOAD AND CLEAN REAL DATA
# ==========================================================

@st.cache_data(show_spinner=False)
def load_sales_data():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Download the same repository used in the notebook.
    if not REPO_DIR.exists():

        result = subprocess.run(
            [
                "git",
                "clone",
                "--depth",
                "1",
                REPO_URL,
                str(REPO_DIR)
            ],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(
                "Git could not download the dataset.\n\n"
                + result.stderr
            )

    # Select only the 12 original monthly CSV files.
    csv_files = sorted(
        glob.glob(
            str(REPO_DIR / "Sales_*_2019.csv")
        )
    )

    if len(csv_files) != 12:
        raise FileNotFoundError(
            f"Expected 12 monthly CSV files, but found "
            f"{len(csv_files)}. Check the downloaded repository."
        )

    # Combine all monthly files.
    dataframes = []

    for file in csv_files:
        monthly_data = pd.read_csv(file)
        dataframes.append(monthly_data)

    sales = pd.concat(
        dataframes,
        ignore_index=True
    )

    raw_rows = len(sales)

    # Validate expected columns.
    required_columns = [
        "Order ID",
        "Product",
        "Quantity Ordered",
        "Price Each",
        "Order Date",
        "Purchase Address"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in sales.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing expected columns: {missing_columns}"
        )

    # ------------------------------------------------------
    # CLEANING — SAME LOGIC AS THE NOTEBOOK
    # ------------------------------------------------------

    # Remove completely empty rows.
    sales = sales.dropna(how="all").copy()

    # Remove repeated header rows.
    sales = sales[
        sales["Order ID"].astype(str).str.strip()
        != "Order ID"
    ].copy()

    # Convert numeric columns.
    sales["Quantity Ordered"] = pd.to_numeric(
        sales["Quantity Ordered"],
        errors="coerce"
    )

    sales["Price Each"] = pd.to_numeric(
        sales["Price Each"],
        errors="coerce"
    )

    # Convert order date.
    sales["Order Date"] = pd.to_datetime(
        sales["Order Date"],
        format="%m/%d/%y %H:%M",
        errors="coerce"
    )

    # Remove rows with missing essential values.
    sales = sales.dropna(
        subset=required_columns
    ).copy()

    # Remove invalid transactions.
    sales = sales[
        (sales["Quantity Ordered"] > 0)
        & (sales["Price Each"] > 0)
    ].copy()

    # Remove duplicate records.
    sales = sales.drop_duplicates().copy()

    # ------------------------------------------------------
    # DERIVED COLUMNS — SAME AS THE NOTEBOOK
    # ------------------------------------------------------

    sales["Sales"] = (
        sales["Quantity Ordered"]
        * sales["Price Each"]
    )

    sales["Month"] = sales["Order Date"].dt.month

    sales["Month Name"] = (
        sales["Order Date"].dt.month_name()
    )

    sales["Hour"] = sales["Order Date"].dt.hour

    sales["City"] = (
        sales["Purchase Address"]
        .str.split(",")
        .str[1]
        .str.strip()
    )

    sales["Day"] = (
        sales["Order Date"].dt.day_name()
    )

    sales["Quantity Ordered"] = (
        sales["Quantity Ordered"].astype(int)
    )

    sales["Month"] = sales["Month"].astype(int)

    sales["Hour"] = sales["Hour"].astype(int)

    return sales, raw_rows, len(csv_files)


# ==========================================================
# 5. HELPER FUNCTIONS
# ==========================================================

def money(value):
    return f"${value:,.2f}"


def section_title(title, subtitle):
    st.markdown(
        f'<div class="section-heading">{title}</div>'
        f'<div class="section-caption">{subtitle}</div>',
        unsafe_allow_html=True
    )


def kpi_card(label, value, note):
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def page_header(title, subtitle):
    st.markdown(
        '<div class="eyebrow">SALES ANALYTICS / 2019 DATA</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="page-title">{title}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


# ==========================================================
# 6. SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.markdown(
    '<div class="brand">SalesPulse</div>',
    unsafe_allow_html=True
)

st.sidebar.markdown(
    '<div class="brand-sub">SALES INTELLIGENCE PLATFORM</div>',
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

st.sidebar.markdown("### WORKSPACE")

pages = [
    "Overview",
    "Monthly Sales",
    "Product Analysis",
    "City Analysis",
    "Hourly Trends",
    "Data Explorer"
]

page = st.sidebar.radio(
    "Navigation",
    pages,
    label_visibility="collapsed"
)


# ==========================================================
# 7. LOAD DATA INTO THE APP
# ==========================================================

try:

    with st.spinner(
        "Loading and cleaning the 2019 sales dataset..."
    ):
        sales, raw_rows, source_file_count = load_sales_data()

except Exception as error:

    st.error("Unable to load the actual sales dataset.")

    st.code(str(error))

    st.markdown("""
    **Check these things:**

    1. Make sure Git is installed on Windows.
    2. Make sure your internet connection is working.
    3. Check that the `data` folder is not missing or incomplete.
    4. Restart the Streamlit app after fixing the issue.
    """)

    st.stop()


# ==========================================================
# 8. SIDEBAR FILTERS
# ==========================================================

st.sidebar.markdown("---")
st.sidebar.markdown("### FILTER DATA")

selected_months = st.sidebar.multiselect(
    "Select months",
    MONTH_ORDER,
    default=MONTH_ORDER
)

city_options = sorted(
    sales["City"].dropna().unique().tolist()
)

selected_cities = st.sidebar.multiselect(
    "Select cities",
    city_options,
    default=city_options
)

product_options = sorted(
    sales["Product"].dropna().unique().tolist()
)

selected_products = st.sidebar.multiselect(
    "Select products",
    product_options,
    default=product_options
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    f"""
    <div style="font-size:11px;color:#9CA3AF;">
        DATA SOURCE<br>
        <b style="color:#FFFFFF;">Real 2019 Sales Data</b><br><br>

        SOURCE FILES<br>
        <b style="color:#FFFFFF;">{source_file_count} Monthly CSVs</b><br><br>

        RAW RECORDS<br>
        <b style="color:#FFFFFF;">{raw_rows:,}</b><br><br>

        CLEANED RECORDS<br>
        <b style="color:#FFFFFF;">{len(sales):,}</b><br><br>

        PROJECT<br>
        <b style="color:#FFFFFF;">Codomax · Project 2</b>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================================
# 9. APPLY FILTERS
# ==========================================================

df = sales[
    sales["Month Name"].isin(selected_months)
    & sales["City"].isin(selected_cities)
    & sales["Product"].isin(selected_products)
].copy()

if df.empty:

    st.warning(
        "No transactions match your selected filters. "
        "Please change or clear a filter."
    )

    st.stop()


# ==========================================================
# 10. KPI CALCULATIONS
# ==========================================================

total_revenue = df["Sales"].sum()

total_orders = df["Order ID"].nunique()

total_units = df["Quantity Ordered"].sum()

average_order_value = (
    total_revenue / total_orders
    if total_orders else 0
)


# ==========================================================
# 11. AGGREGATED DATA
# ==========================================================

monthly = (
    df.groupby(
        ["Month", "Month Name"],
        as_index=False
    )["Sales"]
    .sum()
    .sort_values("Month")
)

products = (
    df.groupby("Product")
    .agg(
        Units_Sold=("Quantity Ordered", "sum"),
        Revenue=("Sales", "sum")
    )
    .reset_index()
    .sort_values("Units_Sold", ascending=False)
)

cities = (
    df.groupby("City")
    .agg(
        Revenue=("Sales", "sum"),
        Units_Sold=("Quantity Ordered", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

hourly = (
    df.groupby("Hour")
    .agg(
        Orders=("Order ID", "nunique"),
        Revenue=("Sales", "sum")
    )
    .reset_index()
    .sort_values("Hour")
)


# ==========================================================
# 12. OVERVIEW PAGE
# ==========================================================

if page == "Overview":

    page_header(
        "Sales Overview",
        "Your business performance at a glance."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi_card(
            "TOTAL REVENUE",
            money(total_revenue),
            "Revenue from selected records"
        )

    with c2:
        kpi_card(
            "TOTAL ORDERS",
            f"{total_orders:,}",
            "Unique order IDs"
        )

    with c3:
        kpi_card(
            "UNITS SOLD",
            f"{total_units:,}",
            "Total quantity purchased"
        )

    with c4:
        kpi_card(
            "AVERAGE ORDER VALUE",
            money(average_order_value),
            "Revenue per unique order"
        )

    st.write("")

    left, right = st.columns([1.5, 1])

    with left:

        section_title(
            "Monthly Revenue",
            "Revenue generated across the selected months."
        )

        fig = px.bar(
            monthly,
            x="Month Name",
            y="Sales",
            text_auto=".2s",
            color="Sales",
            color_continuous_scale=[
                "#C7D2FE",
                "#4F46E5"
            ]
        )

        fig.update_layout(
            height=360,
            margin=dict(l=10, r=10, t=20, b=10),
            xaxis_title="",
            yaxis_title="Revenue (USD)",
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        section_title(
            "Top Products",
            "Products ranked by units sold."
        )

        top_products = (
            products.head(6)
            .sort_values("Units_Sold")
        )

        fig = px.bar(
            top_products,
            x="Units_Sold",
            y="Product",
            orientation="h",
            color="Units_Sold",
            color_continuous_scale=[
                "#BFDBFE",
                "#2563EB"
            ]
        )

        fig.update_layout(
            height=360,
            margin=dict(l=5, r=10, t=20, b=10),
            xaxis_title="Units Sold",
            yaxis_title="",
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    left, right = st.columns(2)

    with left:

        section_title(
            "City Performance",
            "Revenue contribution by city."
        )

        fig = px.bar(
            cities.sort_values("Revenue"),
            x="Revenue",
            y="City",
            orientation="h",
            color="Revenue",
            color_continuous_scale=[
                "#DDD6FE",
                "#7C3AED"
            ]
        )

        fig.update_layout(
            height=350,
            xaxis_title="Revenue (USD)",
            yaxis_title="",
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        section_title(
            "Hourly Order Activity",
            "When are customers placing orders?"
        )

        fig = px.line(
            hourly,
            x="Hour",
            y="Orders",
            markers=True
        )

        fig.update_traces(
            line=dict(
                color="#0F766E",
                width=3
            ),
            marker=dict(size=7)
        )

        fig.update_layout(
            height=350,
            xaxis=dict(
                dtick=2,
                title="Hour of day"
            ),
            yaxis_title="Unique orders",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Business insights
    st.markdown("### Business Insights")

    if not monthly.empty:

        best_month = monthly.loc[
            monthly["Sales"].idxmax()
        ]

        lowest_month = monthly.loc[
            monthly["Sales"].idxmin()
        ]

        st.markdown(
            f"""
            <div class="insight-card">
                <b>Best revenue month:</b>
                {best_month["Month Name"]} generated
                {money(best_month["Sales"])} in revenue.
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="insight-card">
                <b>Lowest revenue month:</b>
                {lowest_month["Month Name"]} generated
                {money(lowest_month["Sales"])} in revenue.
            </div>
            """,
            unsafe_allow_html=True
        )

    if not cities.empty:

        st.markdown(
            f"""
            <div class="insight-card">
                <b>Leading city:</b>
                {cities.iloc[0]["City"]} generated the highest
                revenue of {money(cities.iloc[0]["Revenue"])}.
            </div>
            """,
            unsafe_allow_html=True
        )

    if not products.empty:

        st.markdown(
            f"""
            <div class="insight-card">
                <b>Top-selling product:</b>
                {products.iloc[0]["Product"]} sold
                {int(products.iloc[0]["Units_Sold"]):,} units.
            </div>
            """,
            unsafe_allow_html=True
        )

    if not hourly.empty:

        busiest = hourly.loc[
            hourly["Orders"].idxmax()
        ]

        st.markdown(
            f"""
            <div class="insight-card">
                <b>Busiest order hour:</b>
                {int(busiest["Hour"]):02d}:00 with
                {int(busiest["Orders"]):,} unique orders.
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================================
# 13. MONTHLY SALES PAGE
# ==========================================================

elif page == "Monthly Sales":

    page_header(
        "Monthly Sales",
        "Explore revenue trends and compare monthly performance."
    )

    section_title(
        "Monthly Revenue Trend",
        "Revenue calculated from quantity ordered × unit price."
    )

    fig = px.area(
        monthly,
        x="Month Name",
        y="Sales",
        markers=True,
        color_discrete_sequence=["#4F46E5"]
    )

    fig.update_traces(
        line=dict(width=3),
        fillcolor="rgba(79,70,229,0.12)"
    )

    fig.update_layout(
        height=430,
        xaxis_title="Month",
        yaxis_title="Revenue (USD)",
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#334155"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    if not monthly.empty:

        best = monthly.loc[
            monthly["Sales"].idxmax()
        ]

        worst = monthly.loc[
            monthly["Sales"].idxmin()
        ]

        c1, c2 = st.columns(2)

        c1.metric(
            "Highest Revenue Month",
            best["Month Name"],
            money(best["Sales"])
        )

        c2.metric(
            "Lowest Revenue Month",
            worst["Month Name"],
            money(worst["Sales"])
        )

    section_title(
        "Monthly Data",
        "Detailed monthly revenue summary."
    )

    monthly_display = (
        monthly[["Month Name", "Sales"]]
        .rename(
            columns={
                "Month Name": "Month",
                "Sales": "Revenue (USD)"
            }
        )
    )

    st.dataframe(
        monthly_display,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Monthly Report",
        monthly_display.to_csv(index=False).encode("utf-8"),
        "monthly_sales_summary.csv",
        "text/csv"
    )

# ==========================================================
# 14. PRODUCT ANALYSIS PAGE
# ==========================================================

elif page == "Product Analysis":

    page_header(
        "Product Analysis",
        "Understand product demand, volume and revenue contribution."
    )

    left, right = st.columns(2)

    with left:

        section_title(
            "Units Sold",
            "Products ranked by quantity sold."
        )

        fig = px.bar(
            products.sort_values("Units_Sold"),
            x="Units_Sold",
            y="Product",
            orientation="h",
            color="Units_Sold",
            color_continuous_scale=[
                "#BFDBFE",
                "#2563EB"
            ]
        )

        fig.update_layout(
            height=480,
            xaxis_title="Units Sold",
            yaxis_title="",
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        section_title(
            "Revenue by Product",
            "Which products generate the most revenue?"
        )

        fig = px.bar(
            products.sort_values("Revenue"),
            x="Revenue",
            y="Product",
            orientation="h",
            color="Revenue",
            color_continuous_scale=[
                "#DDD6FE",
                "#6D28D9"
            ]
        )

        fig.update_layout(
            height=480,
            xaxis_title="Revenue (USD)",
            yaxis_title="",
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    section_title(
        "Product Performance",
        "Complete product-level sales summary."
    )

    product_display = products.rename(
        columns={
            "Units_Sold": "Units Sold",
            "Revenue": "Revenue (USD)"
        }
    )

    st.dataframe(
        product_display,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Product Report",
        product_display.to_csv(index=False).encode("utf-8"),
        "product_sales_summary.csv",
        "text/csv"
    )


# ==========================================================
# 15. CITY ANALYSIS PAGE
# ==========================================================

elif page == "City Analysis":

    page_header(
        "City Analysis",
        "Compare sales performance across different locations."
    )

    section_title(
        "Revenue by City",
        "Revenue contribution from each city."
    )

    fig = px.bar(
        cities.sort_values("Revenue"),
        x="Revenue",
        y="City",
        orientation="h",
        color="Revenue",
        color_continuous_scale=[
            "#C4B5FD",
            "#6D28D9"
        ],
        hover_data=[
            "Orders",
            "Units_Sold"
        ]
    )

    fig.update_layout(
        height=450,
        xaxis_title="Revenue (USD)",
        yaxis_title="",
        coloraxis_showscale=False,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#334155"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    section_title(
        "City Performance Table",
        "Compare revenue, units and order volume."
    )

    city_display = cities.rename(
        columns={
            "Revenue": "Revenue (USD)",
            "Units_Sold": "Units Sold",
            "Orders": "Unique Orders"
        }
    )

    st.dataframe(
        city_display,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download City Report",
        city_display.to_csv(index=False).encode("utf-8"),
        "city_sales_summary.csv",
        "text/csv"
    )


# ==========================================================
# 16. HOURLY TRENDS PAGE
# ==========================================================

elif page == "Hourly Trends":

    page_header(
        "Hourly Trends",
        "Discover when customers are most active."
    )

    left, right = st.columns(2)

    with left:

        section_title(
            "Orders by Hour",
            "Unique orders throughout the day."
        )

        fig = px.line(
            hourly,
            x="Hour",
            y="Orders",
            markers=True
        )

        fig.update_traces(
            line=dict(
                color="#0F766E",
                width=3
            ),
            marker=dict(size=8)
        )

        fig.update_layout(
            height=390,
            xaxis=dict(
                dtick=1,
                title="Hour (24-hour format)"
            ),
            yaxis_title="Unique Orders",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        section_title(
            "Revenue by Hour",
            "Revenue generated during each hour."
        )

        fig = px.bar(
            hourly,
            x="Hour",
            y="Revenue",
            color="Revenue",
            color_continuous_scale=[
                "#99F6E4",
                "#0F766E"
            ]
        )

        fig.update_layout(
            height=390,
            xaxis=dict(
                dtick=1,
                title="Hour (24-hour format)"
            ),
            yaxis_title="Revenue (USD)",
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#334155"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    if not hourly.empty:

        busiest = hourly.loc[
            hourly["Orders"].idxmax()
        ]

        st.metric(
            "Busiest Order Hour",
            f'{int(busiest["Hour"]):02d}:00',
            f'{int(busiest["Orders"]):,} unique orders'
        )

    section_title(
        "Hourly Summary",
        "Detailed order activity by hour."
    )

    st.dataframe(
        hourly,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Hourly Report",
        hourly.to_csv(index=False).encode("utf-8"),
        "hourly_sales_summary.csv",
        "text/csv"
    )


# ==========================================================
# 17. DATA EXPLORER PAGE
# ==========================================================

elif page == "Data Explorer":

    page_header(
        "Data Explorer",
        "Search, inspect and export real transaction records."
    )

    section_title(
        "Transaction Records",
        "Search by order ID, product or city."
    )

    st.caption(
        f"Showing {len(df):,} transactions "
        f"from {len(sales):,} cleaned records."
    )

    search = st.text_input(
        "Search records",
        placeholder="Search product, city or order ID..."
    )

    view = df.copy()

    if search.strip():

        term = search.strip()

        mask = (
            view["Order ID"]
            .astype(str)
            .str.contains(term, case=False, na=False)

            | view["Product"]
            .astype(str)
            .str.contains(term, case=False, na=False)

            | view["City"]
            .astype(str)
            .str.contains(term, case=False, na=False)
        )

        view = view[mask]

    display_columns = [
        "Order ID",
        "Product",
        "Quantity Ordered",
        "Price Each",
        "Sales",
        "Order Date",
        "City",
        "Hour",
        "Day"
    ]

    st.dataframe(
        view[display_columns].sort_values(
            "Order Date",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True,
        height=500
    )

    st.download_button(
        "Export Filtered Transactions",
        view.to_csv(index=False).encode("utf-8"),
        "filtered_sales_transactions.csv",
        "text/csv"
    )


# ==========================================================
# 18. FOOTER
# ==========================================================

st.markdown(
    """
    <div class="footer">
        SALESPULSE · CODOMAX PROJECT 2 ·
        REAL 2019 ELECTRONICS SALES DATA
    </div>
    """,
    unsafe_allow_html=True
)
