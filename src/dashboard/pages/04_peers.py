import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import safe_dataframe, get_peer_groups, get_companies, get_financial_ratios
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("👥 Peer Group Comparison Engine")
st.markdown("Analyze side-by-side performance, valuation, and operating efficiency of competing Nifty100 peer groups.")

peers = safe_dataframe(get_peer_groups())
companies = safe_dataframe(get_companies())
ratios = safe_dataframe(get_financial_ratios())

if peers.empty:
    st.error("No peer group data available.")
    st.stop()

# Group selection
peer_groups = sorted(peers["peer_group_name"].dropna().unique().tolist())
selected_group = st.selectbox("Select Peer Group Industry", peer_groups)

group_peers = peers[peers["peer_group_name"] == selected_group]
peer_symbols = group_peers["company_symbol"].tolist()

# Filter company & ratio info
peer_comp_df = companies[companies["id"].isin(peer_symbols)] if not companies.empty else pd.DataFrame()
peer_ratio_df = ratios[ratios["company_id"].isin(peer_symbols)] if not ratios.empty else pd.DataFrame()

st.subheader(f"Group: {selected_group} ({len(peer_symbols)} Companies)")

if not peer_comp_df.empty:
    st.dataframe(peer_comp_df, use_container_width=True, hide_index=True)

st.divider()

if not peer_ratio_df.empty and "company_id" in peer_ratio_df.columns:
    st.subheader("📊 Comparative Metrics Breakdown")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if "return_on_equity_pct" in peer_ratio_df.columns:
            fig_roe = px.bar(
                peer_ratio_df,
                x="company_id",
                y="return_on_equity_pct",
                color="company_id",
                title="Return on Equity (ROE %) Comparison",
                text_auto=".1f",
                template="plotly_white"
            )
            st.plotly_chart(fig_roe, use_container_width=True)
            
    with col2:
        if "net_profit_margin_pct" in peer_ratio_df.columns:
            fig_npm = px.bar(
                peer_ratio_df,
                x="company_id",
                y="net_profit_margin_pct",
                color="company_id",
                title="Net Profit Margin (NPM %) Comparison",
                text_auto=".1f",
                template="plotly_white"
            )
            st.plotly_chart(fig_npm, use_container_width=True)
            
    st.dataframe(peer_ratio_df, use_container_width=True, hide_index=True)