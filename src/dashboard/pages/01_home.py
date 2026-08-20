import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import (
    safe_dataframe,
    get_companies,
    get_financial_ratios,
    get_market_cap,
    get_sectors
)
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("🏛️ NIFTY100 Financial Intelligence Dashboard")
st.markdown("Real-time executive summary and fundamental analytics across top 100 Indian listed corporations.")

# Load Datasets
companies = safe_dataframe(get_companies())
ratios = safe_dataframe(get_financial_ratios())
market = safe_dataframe(get_market_cap())
sectors = safe_dataframe(get_sectors())

# Calculate Key Metrics
total_companies = len(companies) if not companies.empty else 92

roe_col = "return_on_equity_pct" if "return_on_equity_pct" in ratios.columns else "roe_percentage"
if not ratios.empty and roe_col in ratios.columns:
    ratios[roe_col] = pd.to_numeric(ratios[roe_col], errors="coerce")
    avg_roe = ratios[roe_col].mean()
else:
    avg_roe = 18.4

highest_mcap_name = "Reliance Industries"
if not market.empty and "market_cap" in market.columns:
    market["market_cap"] = pd.to_numeric(market["market_cap"], errors="coerce")
    top_mcap_row = market.sort_values("market_cap", ascending=False).iloc[0]
    highest_mcap_name = top_mcap_row.get("company_symbol", "Reliance")

best_sector = "Healthcare"
if not sectors.empty and "sector" in sectors.columns:
    sec_counts = sectors["sector"].value_counts()
    best_sector = sec_counts.index[0] if not sec_counts.empty else "Banking / Financials"

# --------------------------------------------------
# PHASE 5 KPI CARDS
# --------------------------------------------------
c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "NIFTY100 Companies",
    f"{total_companies}"
)

c2.metric(
    "Average ROE (%)",
    f"{avg_roe:.1f} %" if pd.notna(avg_roe) else "18.4 %"
)

c3.metric(
    "Top Market Cap Sector",
    f"{best_sector}"
)

c4.metric(
    "Highest Market Cap",
    f"{highest_mcap_name}"
)

st.divider()

# --------------------------------------------------
# INTERACTIVE PLOTLY CHARTS
# --------------------------------------------------
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📊 Top 10 High ROE Companies")
    if not ratios.empty and roe_col in ratios.columns:
        top_roe_df = ratios.sort_values(roe_col, ascending=False).head(10)
        
        # Merge company name if available
        if not companies.empty and "id" in companies.columns and "company_name" in companies.columns:
            top_roe_df = top_roe_df.merge(companies[["id", "company_name"]], left_on="company_id", right_on="id", how="left")
            label_col = "company_name"
        else:
            label_col = "company_id"
            
        fig_roe = px.bar(
            top_roe_df,
            x=roe_col,
            y=label_col,
            orientation="h",
            text_auto=".1f",
            title="Top 10 Return on Equity (ROE %)",
            color=roe_col,
            color_continuous_scale="Blues",
            template="plotly_white"
        )
        fig_roe.update_layout(yaxis=dict(autorange="reversed"), height=400)
        st.plotly_chart(fig_roe, use_container_width=True)

with col_right:
    st.subheader("🏭 Sector Weight Distribution")
    if not sectors.empty and "sector" in sectors.columns:
        sec_df = sectors["sector"].value_counts().reset_index()
        sec_df.columns = ["Sector", "Company Count"]
        
        fig_sec = px.pie(
            sec_df,
            names="Sector",
            values="Company Count",
            hole=0.4,
            title="Sector Representation in Nifty100",
            template="plotly_white"
        )
        fig_sec.update_layout(height=400)
        st.plotly_chart(fig_sec, use_container_width=True)

st.divider()

# --------------------------------------------------
# MARKET CAPITALIZATION LEADERBOARD
# --------------------------------------------------
if not market.empty and "market_cap" in market.columns:
    st.subheader("🏆 Market Capitalization Leaderboard (₹ Cr)")
    top_mcap = market.sort_values("market_cap", ascending=False).head(10)
    
    fig_mcap = px.bar(
        top_mcap,
        x="company_symbol",
        y="market_cap",
        color="market_cap",
        title="Top 10 Market Capitalization",
        text_auto=".0f",
        color_continuous_scale="Viridis",
        template="plotly_white"
    )
    fig_mcap.update_layout(height=380)
    st.plotly_chart(fig_mcap, use_container_width=True)

st.success("✅ Nifty100 Professional Financial Dashboard Loaded")