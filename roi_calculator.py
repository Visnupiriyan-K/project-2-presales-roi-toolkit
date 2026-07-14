"""
Interactive ROI / Business Case Calculator.

The kind of tool a pre-sales / solutions engineer builds to quantify the
value of automating a manual back-office process (the process this toolkit
models is the same class of problem solved by project-1-dataops-anomaly-poc:
manual transaction review, reconciliation, and reporting).

A prospect (or interviewer) enters their current-state numbers and the app
projects hours saved, dollars saved, payback period, and 3-year ROI.

Run:
    streamlit run roi_calculator.py
"""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Automation ROI Calculator", layout="wide")


def compute_roi(
    monthly_volume,
    minutes_per_item_manual,
    fully_loaded_hourly_rate,
    fte_count,
    error_rate_pct,
    cost_per_error,
    automation_efficiency_pct,
    annual_software_cost,
    one_time_implementation_cost,
):
    manual_hours_per_month = (monthly_volume * minutes_per_item_manual) / 60
    manual_labor_cost_per_month = manual_hours_per_month * fully_loaded_hourly_rate

    hours_saved_per_month = manual_hours_per_month * (automation_efficiency_pct / 100)
    labor_savings_per_month = hours_saved_per_month * fully_loaded_hourly_rate

    errors_per_month = monthly_volume * (error_rate_pct / 100)
    error_cost_per_month = errors_per_month * cost_per_error
    error_reduction_savings_per_month = error_cost_per_month * (automation_efficiency_pct / 100)

    total_monthly_savings = labor_savings_per_month + error_reduction_savings_per_month
    annual_savings = total_monthly_savings * 12
    net_annual_value = annual_savings - annual_software_cost

    total_first_year_cost = annual_software_cost + one_time_implementation_cost
    payback_months = (
        total_first_year_cost / total_monthly_savings if total_monthly_savings > 0 else float("inf")
    )

    years = [1, 2, 3]
    cumulative_savings = [annual_savings * y for y in years]
    cumulative_cost = [
        one_time_implementation_cost + annual_software_cost * y for y in years
    ]
    three_yr_net = cumulative_savings[-1] - cumulative_cost[-1]
    three_yr_roi_pct = (three_yr_net / cumulative_cost[-1]) * 100 if cumulative_cost[-1] else 0

    return {
        "manual_hours_per_month": manual_hours_per_month,
        "hours_saved_per_month": hours_saved_per_month,
        "labor_savings_per_month": labor_savings_per_month,
        "error_cost_per_month": error_cost_per_month,
        "error_reduction_savings_per_month": error_reduction_savings_per_month,
        "total_monthly_savings": total_monthly_savings,
        "annual_savings": annual_savings,
        "net_annual_value": net_annual_value,
        "payback_months": payback_months,
        "years": years,
        "cumulative_savings": cumulative_savings,
        "cumulative_cost": cumulative_cost,
        "three_yr_net": three_yr_net,
        "three_yr_roi_pct": three_yr_roi_pct,
    }


def main():
    st.title("Process Automation ROI Calculator")
    st.caption(
        "Demo tool for quantifying the business case behind automating a manual "
        "review / reconciliation / reporting process — the kind of calculator a "
        "solutions engineer walks a prospect through after discovery."
    )

    with st.sidebar:
        st.header("Current-State Inputs")
        monthly_volume = st.number_input("Monthly items processed (transactions/cases)", value=15000, step=500)
        minutes_per_item = st.number_input("Avg. manual minutes per item", value=4.0, step=0.5)
        fte_count = st.number_input("FTEs performing this task today", value=3, step=1)
        hourly_rate = st.number_input("Fully-loaded hourly rate ($)", value=45.0, step=5.0)
        error_rate = st.slider("Current manual error rate (%)", 0.0, 20.0, 4.0, step=0.5)
        cost_per_error = st.number_input("Avg. cost to remediate one error ($)", value=150.0, step=10.0)

        st.header("Proposed Solution Inputs")
        efficiency_gain = st.slider("Expected automation efficiency gain (%)", 10, 95, 70, step=5)
        annual_software_cost = st.number_input("Annual software/subscription cost ($)", value=60000, step=5000)
        implementation_cost = st.number_input("One-time implementation cost ($)", value=25000, step=5000)

    results = compute_roi(
        monthly_volume, minutes_per_item, hourly_rate, fte_count,
        error_rate, cost_per_error, efficiency_gain,
        annual_software_cost, implementation_cost,
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Hours Saved / Month", f"{results['hours_saved_per_month']:,.0f}")
    col2.metric("Total Monthly Savings", f"${results['total_monthly_savings']:,.0f}")
    col3.metric("Payback Period", f"{results['payback_months']:.1f} months")
    col4.metric("3-Year ROI", f"{results['three_yr_roi_pct']:.0f}%")

    st.subheader("Cumulative Savings vs. Cost (3-Year View)")
    fig = go.Figure()
    fig.add_trace(go.Bar(x=results["years"], y=results["cumulative_savings"], name="Cumulative Savings"))
    fig.add_trace(go.Bar(x=results["years"], y=results["cumulative_cost"], name="Cumulative Cost"))
    fig.update_layout(barmode="group", xaxis_title="Year", yaxis_title="USD")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Savings Breakdown (Monthly)")
    breakdown = pd.DataFrame({
        "Category": ["Labor Savings", "Error-Reduction Savings"],
        "Monthly Value ($)": [
            round(results["labor_savings_per_month"], 2),
            round(results["error_reduction_savings_per_month"], 2),
        ],
    })
    st.table(breakdown)

    st.info(
        f"**Business case summary:** Automating this workflow is projected to save "
        f"**${results['annual_savings']:,.0f}/year**, pay for itself in "
        f"**{results['payback_months']:.1f} months**, and deliver a "
        f"**{results['three_yr_roi_pct']:.0f}% ROI over 3 years**."
    )


if __name__ == "__main__":
    main()
