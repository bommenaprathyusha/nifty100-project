import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import safe_dataframe, get_financial_ratios, get_companies, get_sectors
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("🔍 Phase 4: Professional Stock Screener")
st.markdown("Filter and discover top-performing Nifty100 stocks with live parameter controls.")

# Load data
ratios = safe_dataframe(get_financial_ratios())
companies = safe_dataframe(get_companies())
sectors = safe_dataframe(get_sectors())

if ratios.empty:
    st.error("No financial ratio data available.")
    st.stop()

# Merge company and sector info into ratios if present
df = ratios.copy()
if not companies.empty and "company_name" in companies.columns and "id" in companies.columns:
    df = df.merge(companies[["id", "company_name", "website"]], left_on="company_id", right_on="id", how="left")
    
if not sectors.empty and "company_symbol" in sectors.columns and "sector" in sectors.columns:
    df = df.merge(sectors[["company_symbol", "sector", "industry"]], left_on="company_id", right_on="company_symbol", how="left")

# Convert numeric columns cleanly to float to avoid comparison errors
numeric_cols = ["return_on_equity_pct", "debt_to_equity", "pe_ratio", "market_cap", "net_profit_margin_pct", "operating_profit_margin_pct", "dividend_yield"]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Filters Sidebar / Expander (Matching Screenshot 4 criteria)
with st.expander("⚙️ Professional Filters", expanded=True):
    r1, r2, r3, r4 = st.columns(4)
    with r1:
        min_roe = st.slider("ROE > (%)", min_value=0.0, max_value=50.0, value=10.0, step=1.0)
    with r2:
        max_pe = st.slider("PE <", min_value=0.0, max_value=150.0, value=100.0, step=5.0)
    with r3:
        max_debt = st.slider("Debt / Equity <", min_value=0.0, max_value=5.0, value=2.0, step=0.1)
    with r4:
        min_div = st.slider("Dividend Yield > (%)", min_value=0.0, max_value=10.0, value=0.0, step=0.5)
        
    r5, r6 = st.columns(2)
    with r5:
        sector_list = ["All Sectors"] + (sorted(df["sector"].dropna().unique().tolist()) if "sector" in df.columns else [])
        selected_sector = st.selectbox("Sector Filter", sector_list)
    with r6:
        industry_list = ["All Industries"] + (sorted(df["industry"].dropna().unique().tolist()) if "industry" in df.columns else [])
        selected_industry = st.selectbox("Industry Filter", industry_list)

# Apply filters
filtered_df = df.copy()

if "return_on_equity_pct" in filtered_df.columns:
    filtered_df = filtered_df[(filtered_df["return_on_equity_pct"].isna()) | (filtered_df["return_on_equity_pct"] >= min_roe)]
    
if "debt_to_equity" in filtered_df.columns:
    filtered_df = filtered_df[(filtered_df["debt_to_equity"].isna()) | (filtered_df["debt_to_equity"] <= max_debt)]
    
if "pe_ratio" in filtered_df.columns:
    filtered_df = filtered_df[(filtered_df["pe_ratio"].isna()) | (filtered_df["pe_ratio"] <= max_pe)]

if "dividend_yield" in filtered_df.columns and min_div > 0:
    filtered_df = filtered_df[(filtered_df["dividend_yield"].isna()) | (filtered_df["dividend_yield"] >= min_div)]
    
if selected_sector != "All Sectors" and "sector" in filtered_df.columns:
    filtered_df = filtered_df[filtered_df["sector"] == selected_sector]

if selected_industry != "All Industries" and "industry" in filtered_df.columns:
    filtered_df = filtered_df[filtered_df["industry"] == selected_industry]

# Metrics Summary Cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("Companies Screened", len(filtered_df))
avg_roe = filtered_df["return_on_equity_pct"].mean() if "return_on_equity_pct" in filtered_df.columns else 0
c2.metric("Avg ROE %", f"{avg_roe:.1f}%" if pd.notna(avg_roe) else "0.0%")
avg_pe = filtered_df["pe_ratio"].mean() if "pe_ratio" in filtered_df.columns else 0
c3.metric("Avg P/E", f"{avg_pe:.1f}" if pd.notna(avg_pe) else "0.0")
avg_debt = filtered_df["debt_to_equity"].mean() if "debt_to_equity" in filtered_df.columns else 0
c4.metric("Avg Debt/Equity", f"{avg_debt:.2f}" if pd.notna(avg_debt) else "0.00")

st.divider()

# Interactive Plotly Chart (Safely clipping negative sizes to 0 to prevent Plotly ValueError)
if not filtered_df.empty and "pe_ratio" in filtered_df.columns and "return_on_equity_pct" in filtered_df.columns:
    st.subheader("📊 Valuation vs Performance Scatter Matrix")
    chart_data = filtered_df.dropna(subset=["pe_ratio", "return_on_equity_pct"]).copy()
    if not chart_data.empty:
        if "market_cap" in chart_data.columns:
            # Fill NaN and clip negatives — Plotly requires all-finite non-negative values
            chart_data["size_val"] = pd.to_numeric(chart_data["market_cap"], errors="coerce").fillna(0).clip(lower=0)
            # Only use size if there's meaningful variance (not all zeros)
            size_arg = "size_val" if (chart_data["size_val"] > 0).any() else None
        else:
            size_arg = None

        fig = px.scatter(
            chart_data,
            x="pe_ratio",
            y="return_on_equity_pct",
            size=size_arg,
            size_max=40,
            color="sector" if "sector" in chart_data.columns else None,
            hover_name="company_name" if "company_name" in chart_data.columns else "company_id",
            labels={"pe_ratio": "P/E Ratio", "return_on_equity_pct": "ROE (%)"},
            title="P/E Ratio vs Return on Equity (ROE %)",
            template="plotly_white"
        )
        fig.update_layout(height=450)
        st.plotly_chart(fig, use_container_width=True)

# Data Table & Export
st.subheader("📋 Screened Results")
st.dataframe(filtered_df, use_container_width=True, hide_index=True)

csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "📥 Download Screened Results (CSV)",
    data=csv,
    file_name="screener_results.csv",
    mime="text/csv"
)