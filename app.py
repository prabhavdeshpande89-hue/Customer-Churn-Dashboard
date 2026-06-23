import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

div[data-testid="metric-container"] {
    background-color: #1A1D24;
    border: 1px solid #2A2E39;
    padding: 18px;
    border-radius: 15px;
}

h1,h2,h3 {
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------
@st.cache_data
def load_data():
    return pd.read_excel("data/telco_churn.xlsx")

df = load_data()

# ---------------------------------------------------
# DATA CLEANING
# ---------------------------------------------------
if "TotalCharges" in df.columns:
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

df.dropna(inplace=True)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------
st.sidebar.title("🎛 Dashboard Filters")

st.sidebar.markdown("---")

st.sidebar.markdown("""
<div style='text-align:center'>
<h2>🚀 Horizon TechX</h2>
<p>Customer Analytics Dashboard</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

# Contract Filter
if "Contract" in df.columns:

    contract_filter = st.sidebar.multiselect(
        "Contract Type",
        df["Contract"].unique(),
        default=df["Contract"].unique()
    )

    df = df[df["Contract"].isin(contract_filter)]

# Internet Service Filter
if "InternetService" in df.columns:

    internet_filter = st.sidebar.multiselect(
        "Internet Service",
        df["InternetService"].unique(),
        default=df["InternetService"].unique()
    )

    df = df[df["InternetService"].isin(internet_filter)]

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------
st.markdown("""
<div style='text-align:center;padding:20px'>
    <h1 style='color:#00E5A8;font-size:52px;'>
        📊 Customer Churn Analytics Dashboard
    </h1>
    <h4 style='color:#B0B0B0;'>
        Interactive Business Intelligence Dashboard
    </h4>
</div>
""", unsafe_allow_html=True)

st.divider()

# ---------------------------------------------------
# KPI METRICS
# ---------------------------------------------------
total_customers = len(df)

churned_customers = len(
    df[df["Churn"] == "Yes"]
)

churn_rate = (
    churned_customers /
    total_customers
) * 100

avg_monthly = df["MonthlyCharges"].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "👥 Total Customers",
        f"{total_customers:,}"
    )

with col2:
    st.metric(
        "❌ Churned Customers",
        f"{churned_customers:,}"
    )

with col3:
    st.metric(
        "📉 Churn Rate",
        f"{churn_rate:.2f}%"
    )

with col4:
    st.metric(
        "💰 Avg Charges",
        f"${avg_monthly:.2f}"
    )

st.divider()

# ---------------------------------------------------
# TABS
# ---------------------------------------------------
tab1, tab2, tab3 = st.tabs([
    "📊 Overview",
    "📈 Customer Analysis",
    "📄 Dataset"
])

# ===================================================
# TAB 1
# ===================================================
with tab1:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "Customer Churn Distribution"
        )

        churn_counts = (
            df["Churn"]
            .value_counts()
            .reset_index()
        )

        churn_counts.columns = [
            "Churn",
            "Count"
        ]

        fig = px.pie(
            churn_counts,
            names="Churn",
            values="Count",
            hole=0.55
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader(
            "Contract Type Analysis"
        )

        contract_data = pd.crosstab(
            df["Contract"],
            df["Churn"]
        )

        fig = px.bar(
            contract_data,
            barmode="group"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ===================================================
# TAB 2
# ===================================================
with tab2:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "Monthly Charges vs Churn"
        )

        fig = px.box(
            df,
            x="Churn",
            y="MonthlyCharges",
            color="Churn"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader(
            "Customer Tenure"
        )

        fig = px.histogram(
            df,
            x="tenure",
            nbins=30
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Gender & Senior Citizen
    col1, col2 = st.columns(2)

    with col1:

        gender_data = pd.crosstab(
            df["gender"],
            df["Churn"]
        )

        fig = px.bar(
            gender_data,
            barmode="group",
            title="Gender vs Churn"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        senior_data = pd.crosstab(
            df["SeniorCitizen"],
            df["Churn"]
        )

        fig = px.bar(
            senior_data,
            barmode="group",
            title="Senior Citizen vs Churn"
        )

        fig.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Internet Service
    st.subheader(
        "Internet Service vs Churn"
    )

    internet_data = pd.crosstab(
        df["InternetService"],
        df["Churn"]
    )

    fig = px.bar(
        internet_data,
        barmode="group"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Heatmap
    st.subheader(
        "Correlation Heatmap"
    )

    numeric_df = df.select_dtypes(
        include=["int64", "float64"]
    )

    corr = numeric_df.corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        aspect="auto"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Insights
    st.subheader(
        "📌 Business Insights"
    )

    st.success(f"""
    ✅ Total Customers: {total_customers:,}

    ✅ Churn Rate: {churn_rate:.2f}%

    ✅ Month-to-Month customers have higher churn.

    ✅ Higher monthly charges increase churn risk.

    ✅ Longer tenure customers are more loyal.

    ✅ Contract type strongly impacts retention.
    """)

# ===================================================
# TAB 3
# ===================================================
with tab3:

    st.subheader(
        "Dataset Preview"
    )

    st.dataframe(df)

    csv = df.to_csv(
        index=False
    )

    st.download_button(
        "⬇ Download Filtered Dataset",
        csv,
        "filtered_customer_data.csv",
        "text/csv"
    )

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
st.markdown("---")

st.markdown(
    """
    <div style='text-align:center;color:gray'>
    Built with Streamlit • Customer Churn Dashboard • Horizon TechX Internship 2026
    </div>
    """,
    unsafe_allow_html=True
)