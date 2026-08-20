import streamlit as st
from utils.api import safe_dataframe, get_market_cap


st.title("💰 Market Capitalization")

# -----------------------------
# Load Data
# -----------------------------
market = safe_dataframe(get_market_cap())

if market.empty:
    st.error("No market capitalization data available.")
    st.stop()

required = [
    "company_symbol",
    "market_cap",
    "enterprise_value",
    "pe_ratio",
    "pb_ratio",
    "roe",
    "dividend_yield",
]

missing = [c for c in required if c not in market.columns]

if missing:
    st.error(f"Missing columns : {missing}")
    st.write("Available Columns")
    st.write(list(market.columns))
    st.stop()

# -----------------------------
# Company Selection
# -----------------------------
companies = sorted(market["company_symbol"].dropna().unique())

selected = st.selectbox(
    "Select Company",
    companies
)

company = market[
    market["company_symbol"] == selected
]

latest = company.sort_values("year").iloc[-1]

# -----------------------------
# KPI Cards
# -----------------------------
c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Market Cap",
    f"{latest['market_cap']:,.0f}"
)

c2.metric(
    "Enterprise Value",
    f"{latest['enterprise_value']:,.0f}"
)

c3.metric(
    "P/E Ratio",
    latest["pe_ratio"]
)

c4.metric(
    "P/B Ratio",
    latest["pb_ratio"]
)

st.divider()

# -----------------------------
# Charts
# -----------------------------
st.subheader("Market Capitalization Trend")

chart = company.sort_values("year").set_index("year")

st.line_chart(chart["market_cap"])

st.subheader("Enterprise Value Trend")

st.line_chart(chart["enterprise_value"])

st.subheader("ROE Trend")

st.line_chart(chart["roe"])

st.subheader("Dividend Yield Trend")

st.line_chart(chart["dividend_yield"])

st.divider()

# -----------------------------
# Table
# -----------------------------
st.subheader("Financial Data")

st.dataframe(
    chart.reset_index(),
    use_container_width=True,
    hide_index=True,
)

# -----------------------------
# Download
# -----------------------------
csv = chart.reset_index().to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download CSV",
    csv,
    file_name=f"{selected}_market_cap.csv",
    mime="text/csv",
)