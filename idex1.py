
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="iDEX Defence Innovation Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# ---------------------------
# DATASET (Latest iDEX - Public Info)
# ---------------------------
data = {
    "Year": [2018, 2022, 2023, 2024, 2025],
    "Contracts_Signed": [0, 150, 250, 350, 430],
    "Startups_MSMEs": [0, 200, 350, 500, 619],
    "Problem_Statements": [0, 150, 300, 450, 549],
    "Technology_Focus": [
        "Initiation",
        "Sensors & Robotics",
        "AI & Drones",
        "Satellites & AI",
        "AI & Advanced Systems"
    ]
}

df = pd.DataFrame(data)

# ---------------------------
# TITLE
# ---------------------------
st.title("🛡️ iDEX – Defence Innovation Dashboard")
st.markdown(
    "This dashboard presents **latest publicly available insights** on "
    "**Innovations for Defence Excellence (iDEX)** initiative."
)

# ---------------------------
# KPI METRICS
# ---------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    label="📄 Total Contracts Signed",
    value=df["Contracts_Signed"].iloc[-1]
)

col2.metric(
    label="🏢 Startups / MSMEs Engaged",
    value=df["Startups_MSMEs"].iloc[-1]
)

col3.metric(
    label="📝 Problem Statements",
    value=df["Problem_Statements"].iloc[-1]
)

col4.metric(
    label="🆕 Latest Focus Area",
    value=df["Technology_Focus"].iloc[-1]
)

st.markdown("---")

# ---------------------------
# FILTER
# ---------------------------
selected_year = st.selectbox(
    "📅 Select Year",
    df["Year"].unique()
)

filtered_df = df[df["Year"] == selected_year]

# ---------------------------
# CHARTS
# ---------------------------
col5, col6 = st.columns(2)

with col5:
    fig1 = px.line(
        df,
        x="Year",
        y="Contracts_Signed",
        markers=True,
        title="Growth of iDEX Contracts Over Time"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col6:
    fig2 = px.bar(
        df,
        x="Year",
        y="Startups_MSMEs",
        title="Startups / MSMEs Participation"
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# ---------------------------
# TECHNOLOGY FOCUS TABLE
# ---------------------------
st.subheader("🔍 Technology Focus by Year")
st.dataframe(df, use_container_width=True)

# ---------------------------
# INSIGHTS SECTION
# ---------------------------
st.subheader("📌 Key Insights")
st.write(
    f"""
    • iDEX has shown **continuous growth** in defence innovation projects.  
    • As of **{selected_year}**, major focus is on **{filtered_df['Technology_Focus'].values[0]}**.  
    • Increasing participation of **startups and MSMEs** highlights strong indigenous innovation.
    """
)

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("---")
st.caption("Data Source: Public iDEX & Ministry of Defence information (2024–2025)")