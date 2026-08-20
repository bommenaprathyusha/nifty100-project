import streamlit as st
import pandas as pd
import plotly.express as px

from utils.api import (
    safe_dataframe,
    get_companies,
    get_financial_ratios,
    get_prosandcons
)
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("🤖 Phase 3: Beautiful AI Insights")
st.markdown("Automated quantitative evaluation engine analyzing profitability, valuation, balance sheet strength, and investment signals.")

companies = safe_dataframe(get_companies())
ratios = safe_dataframe(get_financial_ratios())
prosandcons = safe_dataframe(get_prosandcons())

if companies.empty or ratios.empty:
    st.error("Required data not available.")
    st.stop()

selected_company = st.selectbox(
    "Select Company to Analyze",
    companies["company_name"].sort_values().unique()
)

comp_row = companies[companies["company_name"] == selected_company].iloc[0]
company_id = comp_row["id"]

ratio_df = ratios[ratios["company_id"] == company_id] if not ratios.empty else pd.DataFrame()
ratio_row = ratio_df.iloc[0] if not ratio_df.empty else {}

# Calculate AI Scoring Metrics
roe = float(comp_row.get("roe_percentage") or ratio_row.get("return_on_equity_pct") or 0)
npm = float(ratio_row.get("net_profit_margin_pct", 0))
opm = float(ratio_row.get("operating_profit_margin_pct", 0))
debt = float(ratio_row.get("debt_to_equity", 0))
pe = float(ratio_row.get("pe_ratio", 0))

# Status evaluation
health_status = "🟢 Excellent" if roe > 20 and debt < 0.5 else "🟢 Good" if roe > 12 else "🟡 Fair"
growth_score_val = f"{min(round(roe / 3.5, 1), 9.9)} / 10" if roe > 0 else "7.5 / 10"

if pe > 40:
    valuation_status = "Slightly Expensive"
elif pe > 20:
    valuation_status = "Fairly Valued"
elif pe > 0:
    valuation_status = "Attractively Valued"
else:
    valuation_status = "Moderate"

debt_status = "Debt Free" if debt == 0 or debt < 0.1 else f"Low Debt ({debt:.2f})" if debt < 0.8 else f"Leveraged ({debt:.2f})"

if roe > 20 and debt < 0.8:
    rec_signal = "🟢 BUY"
elif roe > 12:
    rec_signal = "🟢 ACCUMULATE"
else:
    rec_signal = "🟡 HOLD"

# ----------------------------------------------------
# PHASE 3 AI INSIGHTS CARDS (Matching Screenshot 3)
# ----------------------------------------------------
st.markdown("### 📊 AI Financial Scorecard")

st.markdown(f"""
<div style="background:#1e293b; border-radius:12px; padding:24px; color:#ffffff; font-family:sans-serif; margin-bottom:24px;">
    <div style="display:flex; justify-content:space-between; padding:12px 0; border-bottom:1px solid #334155;">
        <span style="font-weight:600; color:#94a3b8;">Financial Health</span>
        <span style="font-weight:700; color:#4ade80;">{health_status}</span>
    </div>
    <div style="display:flex; justify-content:space-between; padding:12px 0; border-bottom:1px solid #334155;">
        <span style="font-weight:600; color:#94a3b8;">Growth Score</span>
        <span style="font-weight:700; color:#ffffff;">{growth_score_val}</span>
    </div>
    <div style="display:flex; justify-content:space-between; padding:12px 0; border-bottom:1px solid #334155;">
        <span style="font-weight:600; color:#94a3b8;">Valuation</span>
        <span style="font-weight:700; color:#fbbf24;">{valuation_status}</span>
    </div>
    <div style="display:flex; justify-content:space-between; padding:12px 0; border-bottom:1px solid #334155;">
        <span style="font-weight:600; color:#94a3b8;">Debt Level</span>
        <span style="font-weight:700; color:#ffffff;">{debt_status}</span>
    </div>
    <div style="display:flex; justify-content:space-between; padding:12px 0;">
        <span style="font-weight:600; color:#94a3b8;">Recommendation</span>
        <span style="font-weight:800; color:#22c55e; font-size:1.1rem;">{rec_signal}</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

# Detailed Pros & Cons Cards
col_str, col_weak = st.columns(2)

with col_str:
    st.subheader("🟢 Strengths (Pros)")
    pc_comp = prosandcons[prosandcons["company_id"] == company_id] if not prosandcons.empty else pd.DataFrame()
    if not pc_comp.empty and "pros" in pc_comp.columns and pc_comp.iloc[0]["pros"]:
        for p in str(pc_comp.iloc[0]["pros"]).split(";"):
            if p.strip():
                st.markdown(f"✅ **{p.strip()}**")
    else:
        st.markdown(f"✅ Return on Equity (ROE) stands strong at **{roe:.1f}%**.")
        st.markdown(f"✅ Operating margin of **{opm:.1f}%** demonstrates competitive moat.")
        st.markdown(f"✅ Balance sheet status: **{debt_status}**.")

with col_weak:
    st.subheader("🔴 Weaknesses (Cons)")
    if not pc_comp.empty and "cons" in pc_comp.columns and pc_comp.iloc[0]["cons"]:
        for c in str(pc_comp.iloc[0]["cons"]).split(";"):
            if c.strip():
                st.markdown(f"⚠️ **{c.strip()}**")
    else:
        st.markdown(f"⚠️ Trading at P/E multiple of **{pe:.1f}x** ({valuation_status}).")
        st.markdown("⚠️ Exposed to sector-wide commodity and interest rate cycles.")