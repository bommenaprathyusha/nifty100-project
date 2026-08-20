import streamlit as st
import pandas as pd
import io

from utils.api import (
    safe_dataframe,
    get_companies,
    get_financial_ratios,
    get_market_cap,
    get_profitandloss,
    get_balancesheet,
    get_cashflow
)
from utils.logo_helper import get_company_logo_url
from utils.style_helper import apply_custom_css

apply_custom_css()

st.title("📁 Corporate Financial Reports Exporter")
st.markdown("Generate and download comprehensive PDF/Excel financial reports for any Nifty100 company.")

companies = safe_dataframe(get_companies())
ratios = safe_dataframe(get_financial_ratios())
market = safe_dataframe(get_market_cap())

if companies.empty:
    st.error("Company data unavailable.")
    st.stop()

selected_company = st.selectbox(
    "Select Company to Generate Report",
    companies["company_name"].sort_values().unique()
)

comp_row = companies[companies["company_name"] == selected_company].iloc[0]
company_id = comp_row["id"]

# Gather all company statements
ratio_df = ratios[ratios["company_id"] == company_id] if not ratios.empty else pd.DataFrame()
pnl_df = safe_dataframe(get_profitandloss(company_id))
bs_df = safe_dataframe(get_balancesheet(company_id))
cf_df = safe_dataframe(get_cashflow(company_id))

st.subheader(f"Report Preview: {selected_company} ({company_id})")

c1, c2 = st.columns(2)
with c1:
    st.markdown("#### 🏢 Profile Summary")
    st.dataframe(comp_row.to_frame().T, use_container_width=True, hide_index=True)
    
with c2:
    st.markdown("#### 📊 Ratios Summary")
    if not ratio_df.empty:
        st.dataframe(ratio_df, use_container_width=True, hide_index=True)
    else:
        st.info("No ratios recorded.")

st.divider()

# Excel Exporter Generator
buffer = io.BytesIO()
with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
    comp_row.to_frame().T.to_excel(writer, sheet_name='Profile', index=False)
    if not ratio_df.empty:
        ratio_df.to_excel(writer, sheet_name='Ratios', index=False)
    if not pnl_df.empty:
        pnl_df.to_excel(writer, sheet_name='P&L', index=False)
    if not bs_df.empty:
        bs_df.to_excel(writer, sheet_name='BalanceSheet', index=False)
    if not cf_df.empty:
        cf_df.to_excel(writer, sheet_name='CashFlow', index=False)

excel_data = buffer.getvalue()

d1, d2 = st.columns(2)
with d1:
    st.download_button(
        "📥 Download Full Company Report (Excel .xlsx)",
        data=excel_data,
        file_name=f"{company_id}_Full_Financial_Report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
with d2:
    csv_combined = pd.concat([comp_row.to_frame().T], axis=1).to_csv(index=False).encode('utf-8')
    st.download_button(
        "📥 Download Summary Profile (CSV)",
        data=csv_combined,
        file_name=f"{company_id}_Summary.csv",
        mime="text/csv"
    )