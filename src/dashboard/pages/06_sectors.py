import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import safe_dataframe, get_sectors, get_companies
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("🏭 Sector & Industry Allocation")
st.markdown("Detailed breakdown of index sector weights, industry groupings, and constituent representation.")

sectors = safe_dataframe(get_sectors())

if sectors.empty:
    st.error("No sector allocation data available.")
    st.stop()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Sector Weight Distribution")
    sec_summary = sectors.groupby("sector").size().reset_index(name="Companies")
    fig_sec = px.pie(sec_summary, names="sector", values="Companies", hole=0.4, title="Sector Representation in Nifty100", template="plotly_white")
    fig_sec.update_layout(height=420)
    st.plotly_chart(fig_sec, use_container_width=True)

with col2:
    st.subheader("Industry Breakdown")
    ind_summary = sectors.groupby("industry").size().reset_index(name="Companies").sort_values("Companies", ascending=False).head(10)
    fig_ind = px.bar(ind_summary, x="Companies", y="industry", orientation="h", title="Top 10 Industries by Company Count", color="Companies", template="plotly_white")
    fig_ind.update_layout(height=420)
    st.plotly_chart(fig_ind, use_container_width=True)

st.divider()
st.subheader("📋 Sector Breakdown Table")
st.dataframe(sectors, use_container_width=True, hide_index=True)