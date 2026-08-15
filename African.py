import streamlit as st

# Uncomment this only if Easy_Ratios.py exists
# from Easy_Ratios import show_ratios_dashboard


# ============================================
# Base Financial Data
# ============================================

BASE_DATA = {
    "sales": 297_284,
    "cost_of_sales": 193_236,
    "admin_costs": 73_655,
    "tax_rate": 0.27,
    "fixed_assets": 32_600,
    "inventory": 55_000,
    "debtors": 75_460,
    "bank": 2_440,
    "long_term_liabilities": 34_770,
    "creditors": 38_440,
    "bank_overdraft": 10_000,
    "share_capital": 60_103,
}


# ============================================
# Year Simulator
# ============================================

def run_year(year_num, opening_balance, data):
    
    st.set_page_config(
         page_title="Business Scenario Simulator",
         page_icon="📊",
         layout="wide",
)
    st.title(f"📊 Business Scenario Simulator - Year {year_num}")

    cash_from_operations = 0
    cash_from_investments = 0
    cash_from_financing = 0

    st.sidebar.header(f"Year {year_num} Decisions")

    s1 = st.sidebar.checkbox(
        "Reduce Admin Costs by 10%",
        key=f"y{year_num}_1",
    )

    s2 = st.sidebar.checkbox(
        "Reduce Cost of Sales by 10%",
        key=f"y{year_num}_2",
    )

    s3 = st.sidebar.checkbox(
        "Increase Selling Price by 15%",
        key=f"y{year_num}_3",
    )

   
    # -----------------------
    # Apply Decisions
    # -----------------------

    if s1:
        data["admin_costs"] -= 7_363
        data["bank"] += 7_363
        data["creditors"] += 1_988
        cash_from_operations += 7_363

    if s2:
        data["cost_of_sales"] -= 19_323
        data["bank"] += 19_323
        data["creditors"] += 5_217
        cash_from_operations += 19_323

    if s3:
        data["sales"] += 44_593
        data["bank"] += 44_593
        data["creditors"] += 12_040
        cash_from_operations += 44_593

    
    # -----------------------
    # Income Statement
    # -----------------------

    gross_profit = data["sales"] - data["cost_of_sales"]

    operating_profit = gross_profit - data["admin_costs"]

    tax = operating_profit * data["tax_rate"]

    net_profit = operating_profit - tax

    # -----------------------
    # Balance Sheet
    # -----------------------

    current_assets = (
        data["inventory"]
        + data["debtors"]
        + data["bank"]
    )

    total_assets = (
        data["fixed_assets"]
        + current_assets
    )

    total_liabilities = (
        data["creditors"]
        + data["bank_overdraft"]
        + data["long_term_liabilities"]
    )

    equity = (
        data["share_capital"]
        + net_profit
    )

    # -----------------------
    # Cash Flow
    # -----------------------

    closing_balance = (
        opening_balance
        + cash_from_operations
        + cash_from_investments
        + cash_from_financing
    )

    # -----------------------
    # Ratios
    # -----------------------

    gross_profit_ratio = gross_profit / data["sales"]

    net_profit_ratio = net_profit / data["sales"]

    roi = (
        net_profit / equity
        if equity else 0
    )

    current_ratio = (
        current_assets /
        (data["creditors"] + data["bank_overdraft"])
        if (data["creditors"] + data["bank_overdraft"]) else 0
    )

    debtors_days = (
        data["debtors"] /
        data["sales"]
    ) * 365

    debt_to_equity = (
        total_liabilities / equity
        if equity else 0
    )

    # ===================================
    # Display
    # ===================================

    st.header("Income Statement")

    st.write(f"Sales: R{data['sales']:,.0f}")
    st.write(f"Cost of Sales: R{data['cost_of_sales']:,.0f}")
    st.write(f"Gross Profit: R{gross_profit:,.0f}")
    st.write(f"Admin Costs: R{data['admin_costs']:,.0f}")
    st.write(f"Net Profit: R{net_profit:,.0f}")

    st.divider()

    st.header("Balance Sheet")

    st.write(f"Current Assets: R{current_assets:,.0f}")
    st.write(f"Fixed Assets: R{data['fixed_assets']:,.0f}")
    st.write(f"Total Assets: R{total_assets:,.0f}")

    st.write(f"Liabilities: R{total_liabilities:,.0f}")
    st.write(f"Equity: R{equity:,.0f}")

    st.divider()

    st.header("Cash Flow")

    st.write(f"Opening Cash: R{opening_balance:,.0f}")
    st.write(f"Operating Cash Flow: R{cash_from_operations:,.0f}")
    st.write(f"Investing Cash Flow: R{cash_from_investments:,.0f}")
    st.write(f"Financing Cash Flow: R{cash_from_financing:,.0f}")
    st.write(f"Closing Cash: R{closing_balance:,.0f}")

    st.divider()

    st.header("Financial Ratios")

    st.metric("Gross Profit Margin", f"{gross_profit_ratio:.1%}")
    st.metric("Net Profit Margin", f"{net_profit_ratio:.1%}")
    st.metric("ROI", f"{roi:.1%}")
    st.metric("Current Ratio", f"{current_ratio:.2f}")
    st.metric("Debtors Days", f"{debtors_days:.1f}")
    st.metric("Debt to Equity", f"{debt_to_equity:.2f}")

    return closing_balance, data


# ============================================
# Main Program
# ============================================

def main():

    data = BASE_DATA.copy()

    opening_balance = data["bank"]

    closing_balance, updated_data = run_year(
        year_num=1,
        opening_balance=opening_balance,
        data=data,
    )

    # Uncomment if Easy_Ratios.py is available
    # show_ratios_dashboard(updated_data)


if __name__ == "__main__":
    main()
