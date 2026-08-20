import pandas as pd


def cashflow_intelligence(df):

    results = []

    distress = []

    for _, row in df.iterrows():

        company = row.get("company_id", "")

        sector = row.get("sector", "")

        cfo = row.get("cash_from_operations", 0) or 0

        pat = row.get("profit_after_tax", 0) or 0

        cfi = row.get("cash_from_investing", 0) or 0

        cff = row.get("cash_from_financing", 0) or 0

        sales = row.get("sales", 1) or 1

        fcf = row.get("free_cash_flow_cr", 0) or 0

        # ---------------- CFO QUALITY ---------------- #

        ratio = cfo / pat if pat != 0 else 0

        if ratio >= 1:
            quality = "High Quality"

        elif ratio >= 0.5:
            quality = "Moderate"

        else:
            quality = "Accrual Risk"

        # ---------------- CAPEX ---------------- #

        capex_pct = abs(cfi) / sales * 100

        if capex_pct < 3:
            capex_label = "Asset Light"

        elif capex_pct < 8:
            capex_label = "Moderate"

        else:
            capex_label = "Capital Intensive"

        # ---------------- DISTRESS ---------------- #

        distress_flag = False

        if cfo < 0 and cff > 0:
            distress_flag = True

        # ---------------- DELEVERAGING ---------------- #

        deleveraging = False

        if cff < 0:
            deleveraging = True

        # ---------------- CAPITAL ALLOCATION ---------------- #

        if fcf > 0:
            allocation = "Healthy"

        elif distress_flag:
            allocation = "Distress"

        else:
            allocation = "Neutral"

        results.append({

            "company_id": company,

            "sector": sector,

            "cfo_quality_score": round(ratio,2),

            "cfo_quality_label": quality,

            "capex_intensity_pct": round(capex_pct,2),

            "capex_label": capex_label,

            "fcf": fcf,

            "distress_flag": distress_flag,

            "deleveraging_flag": deleveraging,

            "capital_allocation_label": allocation

        })

        if distress_flag:

            distress.append({

                "company_id": company,

                "sector": sector,

                "CFO": cfo,

                "CFF": cff,

                "PAT": pat

            })

    return pd.DataFrame(results), pd.DataFrame(distress)

# ======================================================
# DAY 11 CASH FLOW KPI FUNCTIONS
# ======================================================

def free_cash_flow(operating_cash_flow, investing_cash_flow):
    """
    Free Cash Flow = Operating Cash Flow + Investing Cash Flow

    Investing cash flow is usually negative.
    Example:
        free_cash_flow(500, -150) -> 350
    """
    return operating_cash_flow + investing_cash_flow


def operating_cash_flow_ratio(operating_cash_flow, current_liabilities):
    if current_liabilities == 0:
        return 0
    return round(operating_cash_flow / current_liabilities, 2)


def cash_conversion_ratio(operating_cash_flow, net_profit):
    if net_profit == 0:
        return 0
    return round(operating_cash_flow / net_profit, 2)

def cfo_quality_score(cash_from_operations, profit_after_tax):
    """
    CFO Quality Score = CFO / PAT
    """
    if profit_after_tax == 0:
        return 0
    return round(cash_from_operations / profit_after_tax, 2)


def cfo_quality_label(score):
    """
    Label based on CFO quality score.
    """
    if score >= 1:
        return "High Quality"
    elif score >= 0.5:
        return "Moderate"
    else:
        return "Accrual Risk"


def capex_intensity(cash_from_investing, sales):
    """
    CapEx Intensity (%) = |Cash From Investing| / Sales × 100
    """
    if sales == 0:
        return 0

    return round(abs(cash_from_investing) / sales * 100, 2)

def fcf_conversion(free_cash_flow, profit_after_tax):
    """
    Free Cash Flow Conversion Ratio
    FCF / PAT
    """
    if profit_after_tax == 0:
        return 0

    return round(free_cash_flow / profit_after_tax, 2)

def capital_allocation_pattern(cfo, cfi, cff):
    """
    Determine the company's capital allocation pattern.
    """

    # Healthy business
    if cfo > 0 and cfi < 0 and cff < 0:
        return "Healthy"

    # Raising debt/equity because operations are weak
    elif cfo < 0 and cff > 0:
        return "Distress"

    # Investing heavily while raising capital
    elif cfo > 0 and cfi < 0 and cff > 0:
        return "Growth"

    # Cash accumulation
    elif cfo > 0 and cfi > 0:
        return "Cash Rich"

    else:
        return "Neutral"