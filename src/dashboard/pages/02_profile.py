import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as gg
import math
import requests

from utils.api import (
    safe_dataframe,
    get_companies,
    get_financial_ratios,
    get_market_cap,
    get_peer_groups,
    get_sectors,
    get_profitandloss,
    get_balancesheet,
    get_cashflow,
    get_prosandcons,
    get_analysis
)
from utils.logo_helper import get_company_logo_url, get_company_domain
from utils.style_helper import apply_custom_css

apply_custom_css()

# Extra premium CSS for profile page
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
* { font-family: 'Inter', sans-serif; }

.header-card {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #1e3a5f 100%);
    border-radius: 20px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 20px 40px -10px rgba(0,0,0,0.3);
    border: 1px solid rgba(255,255,255,0.07);
}
.header-company-name {
    font-size: 1.9rem;
    font-weight: 800;
    color: #ffffff;
    margin: 0 0 8px 0;
    letter-spacing: -0.5px;
}
.header-symbol {
    display: inline-block;
    background: rgba(59,130,246,0.25);
    color: #93c5fd;
    border: 1px solid rgba(59,130,246,0.4);
    border-radius: 6px;
    padding: 3px 10px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-right: 6px;
}
.header-badge {
    display: inline-block;
    background: rgba(255,255,255,0.08);
    color: #cbd5e1;
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 6px;
    padding: 3px 10px;
    font-size: 0.78rem;
    font-weight: 500;
    margin-right: 6px;
}

/* ---- LOGO ----
   Structure:
     .logo-box (relative, positioned)
       .logo-initials-bg   -> always rendered underneath, shows initials
       img.logo-img        -> only emitted at all if the URL was verified
                               server-side to be reachable (see
                               logo_is_reachable()). Streamlit's markdown
                               sanitizer strips inline event handlers like
                               onerror, so we never rely on that anymore —
                               the check happens in Python before the <img>
                               tag is ever built.
*/
.logo-box {
    position: relative;
    width: 80px; height: 80px;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    border: 2px solid rgba(255,255,255,0.15);
    flex-shrink: 0;
}
.logo-initials-bg {
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    border-radius: 14px;
    background: linear-gradient(135deg, #3b82f6, #1d4ed8);
    display: flex; align-items: center; justify-content: center;
    color: #ffffff;
    font-size: 1.5rem;
    font-weight: 800;
    letter-spacing: 1px;
}
.logo-img {
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: #ffffff;
    object-fit: contain;
    padding: 8px;
    box-sizing: border-box;
}
.visit-btn {
    display: inline-block;
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    color: white !important;
    text-decoration: none !important;
    padding: 10px 20px;
    border-radius: 10px;
    font-weight: 600;
    font-size: 0.9rem;
    box-shadow: 0 4px 12px rgba(37,99,235,0.35);
    transition: all 0.2s;
    cursor: pointer;
}
.metric-card {
    background: linear-gradient(135deg, #f8fafc, #f1f5f9);
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 18px 20px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    transition: transform 0.2s, box-shadow 0.2s;
}
.metric-card:hover { transform: translateY(-3px); box-shadow: 0 8px 20px rgba(0,0,0,0.08); }
.metric-label { font-size: 0.72rem; font-weight: 700; color: #64748b; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 6px; }
.metric-value { font-size: 1.5rem; font-weight: 800; color: #0f172a; }
.metric-unit  { font-size: 0.75rem; font-weight: 500; color: #94a3b8; margin-top: 2px; }
.kv-table { width:100%; border-collapse:collapse; }
.kv-table tr:hover td { background: #f8fafc; }
.kv-table td { padding: 12px 16px; border-bottom: 1px solid #f1f5f9; font-size: 0.93rem; }
.kv-table td.label { font-weight: 600; color: #475569; width: 38%; background: #fafafa; border-right: 1px solid #f1f5f9; }
.kv-table td.value { color: #0f172a; font-weight: 500; }
.kv-table a { color: #2563eb; text-decoration: none; }
.kv-table a:hover { text-decoration: underline; }
.ai-card {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    border-radius: 16px; padding: 24px; color: #fff; margin-bottom: 20px;
    border: 1px solid rgba(255,255,255,0.07);
}
.ai-row { display: flex; justify-content: space-between; align-items: center;
          padding: 14px 0; border-bottom: 1px solid rgba(255,255,255,0.07); }
.ai-row:last-child { border-bottom: none; }
.ai-label { font-weight: 600; color: #94a3b8; font-size: 0.9rem; }
.ai-value { font-weight: 700; font-size: 1rem; }
</style>
""", unsafe_allow_html=True)


# ─── HELPERS ──────────────────────────────────────────────────────────────────
def is_missing(v):
    """True for None, NaN, empty string, or the literal 'N/A'."""
    if v is None:
        return True
    if isinstance(v, float) and math.isnan(v):
        return True
    if isinstance(v, str) and (v.strip() == "" or v.strip().upper() == "N/A"):
        return True
    return False


def first_valid(*values, default="N/A"):
    """Return the first value that isn't missing/NaN/empty. Correctly
    handles 0 as a legitimate value (unlike `a or b or default`)."""
    for v in values:
        if not is_missing(v):
            return v
    return default


def fmt(v, prefix="", suffix="", decimals=1):
    if is_missing(v):
        return "—"
    if isinstance(v, (int, float)):
        return f"{prefix}{v:,.{decimals}f}{suffix}"
    return str(v)


@st.cache_data(ttl=3600, show_spinner=False)
def logo_is_reachable(url: str) -> bool:
    """Server-side check for whether a logo URL actually resolves to an
    image. We do this in Python instead of relying on the <img onerror=...>
    trick because Streamlit sanitizes unsafe_allow_html output (DOMPurify)
    and strips inline event-handler attributes like onerror — so that
    fallback never actually fires client-side, leaving a broken-image icon
    permanently stacked on top of the initials layer.
    """
    if not url:
        return False
    try:
        resp = requests.head(url, timeout=2.5, allow_redirects=True)
        if resp.status_code == 200 and "image" in resp.headers.get("content-type", ""):
            return True
        # Some CDNs (Clearbit included) respond poorly to HEAD — retry with GET.
        resp = requests.get(url, timeout=2.5, stream=True)
        return resp.status_code == 200 and "image" in resp.headers.get("content-type", "")
    except requests.RequestException:
        return False


# ─── LOAD DATA ───────────────────────────────────────────────────────────────
companies = safe_dataframe(get_companies())
ratios    = safe_dataframe(get_financial_ratios())
market    = safe_dataframe(get_market_cap())
sectors   = safe_dataframe(get_sectors())
peers     = safe_dataframe(get_peer_groups())

if companies.empty:
    st.error("⚠️ No company data available.")
    st.stop()

# ─── COMPANY SELECTOR ────────────────────────────────────────────────────────
selected_company_name = st.selectbox(
    "🔍 Search & Select Company",
    companies["company_name"].sort_values().unique(),
    index=0
)

company_df = companies[companies["company_name"] == selected_company_name]
if company_df.empty:
    st.warning("Company not found.")
    st.stop()

row        = company_df.iloc[0]
company_id = row.get("id", "")

# Sector / Industry
sec_row       = sectors[sectors["company_symbol"] == company_id] if not sectors.empty else pd.DataFrame()
sector_name   = sec_row.iloc[0]["sector"]   if not sec_row.empty and "sector"   in sec_row.columns else "Nifty100"
industry_name = sec_row.iloc[0]["industry"] if not sec_row.empty and "industry" in sec_row.columns else "Equity"

# Ratios / Market cap
ratio_df  = ratios[ratios["company_id"] == company_id] if not ratios.empty else pd.DataFrame()
ratio_row = ratio_df.iloc[0] if not ratio_df.empty else {}
mkt_df    = market[market["company_symbol"] == company_id] if not market.empty else pd.DataFrame()
mkt_row   = mkt_df.iloc[0] if not mkt_df.empty else {}

# Key values (fixed: 0 is a valid value, NaN is not silently kept)
roe_val  = first_valid(row.get("roe_percentage"), ratio_row.get("return_on_equity_pct"))
roce_val = first_valid(row.get("roce_percentage"))
bv_val   = first_valid(row.get("book_value"))
fv_val   = first_valid(row.get("face_value"))
mcap_val = first_valid(ratio_row.get("market_cap"), mkt_row.get("market_cap"))
pe_val   = first_valid(ratio_row.get("pe_ratio"), mkt_row.get("pe_ratio"))

# ─── LOGO ────────────────────────────────────────────────────────────────────
website  = str(row.get("website", "") or "")
domain   = get_company_domain(website)
logo_url = f"https://logo.clearbit.com/{domain}" if domain else None
logo_ok  = logo_is_reachable(logo_url)
initials = "".join([w[0] for w in selected_company_name.split() if w and w[0].isalnum()][:2]).upper() or "NI"

# ─── HEADER CARD (using st.columns — no nested f-string HTML) ────────────────
st.markdown('<div class="header-card">', unsafe_allow_html=True)

col_logo, col_info, col_btn = st.columns([1, 6, 2])

with col_logo:
    # Initials always render as the base layer. The <img> is only
    # included at all if we've already confirmed (server-side, above)
    # that the URL actually resolves to an image — so there's never a
    # broken-image icon sitting on top, and no dependency on onerror.
    logo_html = f'<div class="logo-box"><div class="logo-initials-bg">{initials}</div>'
    if logo_url and logo_ok:
        logo_html += (
            f'<img class="logo-img" src="{logo_url}" alt="{selected_company_name}"/>'
        )
    logo_html += '</div>'
    st.markdown(logo_html, unsafe_allow_html=True)

with col_info:
    st.markdown(f'<p class="header-company-name">{selected_company_name}</p>', unsafe_allow_html=True)
    st.markdown(
        f'<span class="header-symbol">NSE: {company_id}</span>'
        f'<span class="header-badge">📂 {sector_name}</span>'
        f'<span class="header-badge">🏭 {industry_name}</span>',
        unsafe_allow_html=True
    )

with col_btn:
    web_href = website if website.startswith("http") else f"https://{website}" if website else "#"
    st.markdown(
        f'<br/><a href="{web_href}" target="_blank" class="visit-btn">🌐 Visit Website</a>',
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# ─── METRICS ROW ─────────────────────────────────────────────────────────────
m1, m2, m3, m4, m5, m6 = st.columns(6)
cards = [
    (m1, "ROE",         fmt(roe_val,  suffix=" %"),  "Return on Equity"),
    (m2, "ROCE",        fmt(roce_val, suffix=" %"),  "Return on Capital"),
    (m3, "Book Value",  fmt(bv_val,   prefix="₹"),   "Per Share"),
    (m4, "Face Value",  fmt(fv_val,   prefix="₹"),   "Per Share"),
    (m5, "Market Cap",  fmt(mcap_val, prefix="₹", decimals=0), "Crores"),
    (m6, "P/E Ratio",   fmt(pe_val,   suffix=" x"),  "Price to Earnings"),
]
for col, label, value, unit in cards:
    with col:
        st.markdown(
            f'<div class="metric-card">'
            f'<div class="metric-label">{label}</div>'
            f'<div class="metric-value">{value}</div>'
            f'<div class="metric-unit">{unit}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

st.markdown("<br/>", unsafe_allow_html=True)

# ─── TABS ────────────────────────────────────────────────────────────────────
tab_overview, tab_ratios, tab_pnl, tab_bs, tab_cf, tab_peers, tab_sector, tab_reports, tab_ai = st.tabs([
    "📋 Overview", "📊 Ratios", "📈 P&L", "🏦 Balance Sheet",
    "💸 Cash Flow", "👥 Peers", "🏭 Sector", "📁 Reports", "🤖 AI Score"
])

# ── TAB 1: OVERVIEW ──────────────────────────────────────────────────────────
with tab_overview:
    col_left, col_right = st.columns([3, 2])
    with col_left:
        st.subheader("📖 Company Information")
        info_html = f"""
        <table class="kv-table">
            <tr><td class="label">Company Name</td><td class="value">{row.get('company_name','—')}</td></tr>
            <tr><td class="label">NSE Symbol</td><td class="value"><strong>{company_id}</strong></td></tr>
            <tr><td class="label">Sector</td><td class="value">{sector_name}</td></tr>
            <tr><td class="label">Industry</td><td class="value">{industry_name}</td></tr>
            <tr><td class="label">Website</td><td class="value"><a href="{web_href}" target="_blank">{web_href}</a></td></tr>
            <tr><td class="label">NSE Profile</td><td class="value"><a href="{row.get('nse_profile','#')}" target="_blank">View on NSE ↗</a></td></tr>
            <tr><td class="label">BSE Profile</td><td class="value"><a href="{row.get('bse_profile','#')}" target="_blank">View on BSE ↗</a></td></tr>
            <tr><td class="label">Face Value</td><td class="value">₹ {fmt(fv_val)}</td></tr>
            <tr><td class="label">Book Value</td><td class="value">₹ {fmt(bv_val)}</td></tr>
            <tr><td class="label">ROE</td><td class="value">{fmt(roe_val, suffix=' %')}</td></tr>
            <tr><td class="label">ROCE</td><td class="value">{fmt(roce_val, suffix=' %')}</td></tr>
        </table>
        """
        st.markdown(info_html, unsafe_allow_html=True)
        if row.get("about_company"):
            st.markdown("### 📝 About")
            st.info(row["about_company"])

    with col_right:
        st.subheader("💡 Key Signals")
        pc_df   = safe_dataframe(get_prosandcons(company_id))
        pc_comp = pc_df[pc_df["company_id"] == company_id] if not pc_df.empty else pd.DataFrame()
        if not pc_comp.empty and "pros" in pc_comp.columns:
            pros_text = pc_comp.iloc[0].get("pros", "")
            cons_text = pc_comp.iloc[0].get("cons", "")
            st.markdown("#### 🟢 Strengths")
            for p in str(pros_text).split(";"):
                if p.strip(): st.markdown(f"✅ {p.strip()}")
            st.markdown("#### 🔴 Cautions")
            for c in str(cons_text).split(";"):
                if c.strip(): st.markdown(f"⚠️ {c.strip()}")
        else:
            st.markdown("#### 🟢 Strengths")
            st.markdown(f"✅ ROE of **{fmt(roe_val, suffix='%')}** — strong capital efficiency")
            st.markdown("✅ Top Nifty100 constituent with high liquidity")
            st.markdown("#### 🔴 Cautions")
            st.markdown("⚠️ Monitor debt-to-equity ratio & valuation multiples")

# ── TAB 2: FINANCIAL RATIOS ──────────────────────────────────────────────────
with tab_ratios:
    st.subheader("📊 Key Financial Ratios")
    if not ratio_df.empty:
        npm = ratio_row.get("net_profit_margin_pct", "N/A")
        opm = ratio_row.get("operating_profit_margin_pct", "N/A")
        dte = ratio_row.get("debt_to_equity", "N/A")
        ic  = ratio_row.get("interest_coverage", "N/A")
        r1, r2, r3, r4 = st.columns(4)
        r1.metric("Net Profit Margin",     fmt(npm, suffix=" %", decimals=2))
        r2.metric("Operating Margin",      fmt(opm, suffix=" %", decimals=2))
        r3.metric("Debt / Equity",         fmt(dte, decimals=2))
        r4.metric("Interest Coverage",     fmt(ic, suffix=" x", decimals=2))
        st.divider()
        ratio_chart_df = pd.DataFrame({
            "Metric": ["ROE %", "OPM %", "NPM %", "D/E Ratio"],
            "Value": [
                float(roe_val) if isinstance(roe_val,(int,float)) else 0,
                float(opm)     if isinstance(opm,(int,float))     else 0,
                float(npm)     if isinstance(npm,(int,float))     else 0,
                float(dte)     if isinstance(dte,(int,float))     else 0,
            ]
        })
        fig = px.bar(ratio_chart_df, x="Metric", y="Value", color="Metric",
                     title=f"Financial Ratios — {selected_company_name}",
                     text_auto=".1f", color_discrete_sequence=px.colors.qualitative.Bold)
        fig.update_layout(template="plotly_white", height=360, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(ratio_df, use_container_width=True, hide_index=True)
    else:
        st.info("Financial ratio data unavailable for this company.")

# ── TAB 3: P&L ───────────────────────────────────────────────────────────────
with tab_pnl:
    st.subheader("📈 Multi-Year Profit & Loss")
    pnl_df   = safe_dataframe(get_profitandloss(company_id))
    pnl_comp = pnl_df[pnl_df["company_id"] == company_id] if not pnl_df.empty else pd.DataFrame()
    if not pnl_comp.empty and "year" in pnl_comp.columns:
        pnl_comp = pnl_comp.sort_values("year")
        fig_pnl = gg.Figure()
        if "sales" in pnl_comp.columns:
            fig_pnl.add_trace(gg.Scatter(x=pnl_comp["year"], y=pnl_comp["sales"],
                mode="lines+markers", name="Revenue (Sales)",
                line=dict(color="#3b82f6", width=3),
                fill="tozeroy", fillcolor="rgba(59,130,246,0.08)"))
        if "net_profit" in pnl_comp.columns:
            fig_pnl.add_trace(gg.Scatter(x=pnl_comp["year"], y=pnl_comp["net_profit"],
                mode="lines+markers", name="Net Profit",
                line=dict(color="#10b981", width=3),
                fill="tozeroy", fillcolor="rgba(16,185,129,0.08)"))
        fig_pnl.update_layout(title=f"Revenue & Profit Trend — {selected_company_name}",
            template="plotly_white", xaxis_title="Year", yaxis_title="₹ Crores", height=420)
        st.plotly_chart(fig_pnl, use_container_width=True)
        st.dataframe(pnl_comp, use_container_width=True, hide_index=True)
    else:
        st.info("P&L records unavailable for this company.")

# ── TAB 4: BALANCE SHEET ─────────────────────────────────────────────────────
with tab_bs:
    st.subheader("🏦 Multi-Year Balance Sheet")
    bs_df   = safe_dataframe(get_balancesheet(company_id))
    bs_comp = bs_df[bs_df["company_id"] == company_id] if not bs_df.empty else pd.DataFrame()
    if not bs_comp.empty and "year" in bs_comp.columns:
        bs_comp = bs_comp.sort_values("year")
        fig_bs = gg.Figure()
        if "total_assets" in bs_comp.columns:
            fig_bs.add_trace(gg.Bar(x=bs_comp["year"], y=bs_comp["total_assets"],
                name="Total Assets", marker_color="#3b82f6"))
        if "total_liabilities" in bs_comp.columns:
            fig_bs.add_trace(gg.Bar(x=bs_comp["year"], y=bs_comp["total_liabilities"],
                name="Total Liabilities", marker_color="#f87171"))
        fig_bs.update_layout(title=f"Assets vs Liabilities — {selected_company_name}",
            barmode="group", template="plotly_white", height=420)
        st.plotly_chart(fig_bs, use_container_width=True)
        st.dataframe(bs_comp, use_container_width=True, hide_index=True)
    else:
        st.info("Balance sheet records unavailable.")

# ── TAB 5: CASH FLOW ─────────────────────────────────────────────────────────
with tab_cf:
    st.subheader("💸 Multi-Year Cash Flow")
    cf_df   = safe_dataframe(get_cashflow(company_id))
    cf_comp = cf_df[cf_df["company_id"] == company_id] if not cf_df.empty else pd.DataFrame()
    if not cf_comp.empty and "year" in cf_comp.columns:
        cf_comp = cf_comp.sort_values("year")
        fig_cf = gg.Figure()
        if "operating_activity" in cf_comp.columns:
            fig_cf.add_trace(gg.Bar(x=cf_comp["year"], y=cf_comp["operating_activity"],
                name="Operating (CFO)", marker_color="#10b981"))
        if "net_cash_flow" in cf_comp.columns:
            fig_cf.add_trace(gg.Scatter(x=cf_comp["year"], y=cf_comp["net_cash_flow"],
                mode="lines+markers", name="Net Cash Flow",
                line=dict(color="#8b5cf6", width=3)))
        fig_cf.update_layout(title=f"Cash Flow Dynamics — {selected_company_name}",
            template="plotly_white", height=420)
        st.plotly_chart(fig_cf, use_container_width=True)
        st.dataframe(cf_comp, use_container_width=True, hide_index=True)
    else:
        st.info("Cash flow records unavailable.")

# ── TAB 6: PEERS ─────────────────────────────────────────────────────────────
with tab_peers:
    st.subheader("👥 Peer Group Comparison")
    if not peers.empty and "company_symbol" in peers.columns:
        primary = peers[peers["company_symbol"] == company_id]
        if not primary.empty:
            group_name  = primary.iloc[0]["peer_group_name"]
            group_peers = peers[peers["peer_group_name"] == group_name]
            peer_syms   = group_peers["company_symbol"].tolist()
            peer_cos    = companies[companies["id"].isin(peer_syms)]
            st.info(f"**Peer Group:** {group_name}  |  **{len(peer_syms)} companies**")
            display_cols = [c for c in ["id","company_name","roe_percentage","roce_percentage","book_value","face_value"] if c in peer_cos.columns]
            st.dataframe(peer_cos[display_cols], use_container_width=True, hide_index=True)
        else:
            st.info("Peer group not assigned for this company.")
    else:
        st.info("Peer group data unavailable.")

# ── TAB 7: SECTOR ────────────────────────────────────────────────────────────
with tab_sector:
    st.subheader(f"🏭 Sector & Industry Overview")
    st.markdown(f"**Sector:** `{sector_name}` &nbsp;|&nbsp; **Industry:** `{industry_name}`")
    if not sectors.empty and "sector" in sectors.columns:
        sec_peers = sectors[sectors["sector"] == sector_name]
        st.metric("Companies in Sector", len(sec_peers))
        if not sec_peers.empty:
            fig_sec = px.pie(sec_peers, names="company_symbol",
                values="weight" if "weight" in sec_peers.columns else None,
                title=f"Sector Distribution — {sector_name}", hole=0.45,
                template="plotly_white")
            fig_sec.update_layout(height=380)
            st.plotly_chart(fig_sec, use_container_width=True)
        st.dataframe(sec_peers, use_container_width=True, hide_index=True)

# ── TAB 8: REPORTS ───────────────────────────────────────────────────────────
with tab_reports:
    st.subheader("📁 Documents & Reports")
    st.write(f"Downloadable financial data exports for **{selected_company_name}**.")
    col_d1, col_d2 = st.columns(2)
    with col_d1:
        st.download_button("📥 Download Profile (CSV)",
            data=company_df.to_csv(index=False).encode("utf-8"),
            file_name=f"{company_id}_profile.csv", mime="text/csv")
    with col_d2:
        st.download_button("📥 Download Ratios (CSV)",
            data=ratio_df.to_csv(index=False).encode("utf-8") if not ratio_df.empty else b"",
            file_name=f"{company_id}_ratios.csv", mime="text/csv")

# ── TAB 9: AI SCORE ──────────────────────────────────────────────────────────
with tab_ai:
    st.subheader("🤖 AI Investment Evaluation Engine")
    roe_num = float(roe_val) if isinstance(roe_val,(int,float)) else 0
    score   = 50
    if roe_num > 25: score += 30
    elif roe_num > 15: score += 20
    elif roe_num > 10: score += 10
    dte_val = ratio_row.get("debt_to_equity", None)
    if isinstance(dte_val,(int,float)):
        if dte_val < 0.5: score += 20
        elif dte_val < 1.0: score += 10
    score = min(score, 98)

    if score >= 80:
        rec_label   = "🟢 Strong Buy"
        rec_color   = "#22c55e"
        summary_txt = f"{selected_company_name} demonstrates exceptional capital efficiency (ROE {fmt(roe_val, suffix='%')}). Ideal long-term compounder."
    elif score >= 60:
        rec_label   = "🟡 Buy / Accumulate"
        rec_color   = "#fbbf24"
        summary_txt = f"{selected_company_name} shows solid operating metrics. Recommended for strategic portfolio allocation."
    else:
        rec_label   = "🔵 Hold / Watch"
        rec_color   = "#60a5fa"
        summary_txt = f"{selected_company_name} is stable but warrants monitoring on debt & valuation."

    col_s1, col_s2, col_s3, col_s4 = st.columns(4)
    col_s1.metric("AI Score",          f"{score} / 100")
    col_s2.metric("Recommendation",    rec_label)
    col_s3.metric("Growth Score",      "85 / 100" if score > 70 else "65 / 100")
    col_s4.metric("Financial Health",  "Excellent" if score > 75 else "Good")

    st.markdown(f"""
    <div class="ai-card">
        <div class="ai-row">
            <span class="ai-label">Financial Health</span>
            <span class="ai-value" style="color:#4ade80;">{'🟢 Excellent' if score > 75 else '🟡 Good'}</span>
        </div>
        <div class="ai-row">
            <span class="ai-label">Return on Equity</span>
            <span class="ai-value">{fmt(roe_val, suffix=' %')}</span>
        </div>
        <div class="ai-row">
            <span class="ai-label">Debt Level</span>
            <span class="ai-value">{'Debt Free' if not isinstance(dte_val,(int,float)) or dte_val < 0.1 else f'{dte_val:.2f}x'}</span>
        </div>
        <div class="ai-row">
            <span class="ai-label">P/E Valuation</span>
            <span class="ai-value" style="color:#fbbf24;">{fmt(pe_val, suffix=' x')}</span>
        </div>
        <div class="ai-row">
            <span class="ai-label">Recommendation</span>
            <span class="ai-value" style="color:{rec_color}; font-size:1.1rem;">{rec_label}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### 📋 AI Investment Thesis")
    st.success(summary_txt)