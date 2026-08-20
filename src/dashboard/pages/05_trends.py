import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import safe_dataframe, get_analysis, get_companies
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("📈 Multi-Year Growth & Trend Analytics")
st.markdown("Track long-term compounded sales growth, profit expansion, and stock price CAGR across Nifty100 constituents.")

analysis_df = safe_dataframe(get_analysis())
companies = safe_dataframe(get_companies())

if analysis_df.empty:
    st.error("No growth trend analysis data available.")
    st.stop()

if not companies.empty and "company_name" in companies.columns and "id" in companies.columns:
    df = analysis_df.merge(companies[["id", "company_name"]], left_on="company_id", right_on="id", how="left")
else:
    df = analysis_df.copy()

st.subheader("📊 Key Performance Compounded Metrics")
st.dataframe(df, use_container_width=True, hide_index=True)

csv = df.to_csv(index=False).encode("utf-8")
st.download_button(
    "📥 Download Growth Trends (CSV)",
    data=csv,
    file_name="growth_trends.csv",
    mime="text/csv"
)