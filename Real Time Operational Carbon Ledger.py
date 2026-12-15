import math
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="ROCL — Real-Time Operational Carbon Ledger",
    layout="wide",
)

# Forest-green styling
st.markdown(
    """
    <style>
        .stApp { background-color: #f7faf7; color: #1f2933; }
        .rocl-header {
            background: linear-gradient(135deg, #1b4332, #2d6a4f);
            color: #ffffff;
            padding: 22px 26px;
            border-radius: 14px;
            border-bottom: 4px solid #d4a373;
            margin-bottom: 18px;
        }
        .rocl-card {
            background: #ffffff;
            border: 1px solid #d4e2d8;
            border-radius: 12px;
            padding: 18px 20px;
            margin-bottom: 16px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Exact 12-month simulation table from your paper
PAPER_SIMULATION = [
    {"Month": "Apr 2025", "Green Share (%)": 10, "Spend-Based (tCO2e)": 179.96, "ROCL Method (tCO2e)": 175.47, "Overstatement Variance": 4.49},
    {"Month": "May 2025", "Green Share (%)": 16, "Spend-Based (tCO2e)": 187.19, "ROCL Method (tCO2e)": 167.77, "Overstatement Variance": 19.42},
    {"Month": "Jun 2025", "Green Share (%)": 22, "Spend-Based (tCO2e)": 194.41, "ROCL Method (tCO2e)": 160.07, "Overstatement Variance": 34.34},
    {"Month": "Jul 2025", "Green Share (%)": 28, "Spend-Based (tCO2e)": 201.64, "ROCL Method (tCO2e)": 152.37, "Overstatement Variance": 49.27},
    {"Month": "Aug 2025", "Green Share (%)": 34, "Spend-Based (tCO2e)": 208.86, "ROCL Method (tCO2e)": 144.67, "Overstatement Variance": 64.19},
    {"Month": "Sep 2025", "Green Share (%)": 40, "Spend-Based (tCO2e)": 216.09, "ROCL Method (tCO2e)": 136.67, "Overstatement Variance": 79.42},
    {"Month": "Oct 2025", "Green Share (%)": 46, "Spend-Based (tCO2e)": 223.31, "ROCL Method (tCO2e)": 129.27, "Overstatement Variance": 94.04},
    {"Month": "Nov 2025", "Green Share (%)": 52, "Spend-Based (tCO2e)": 230.54, "ROCL Method (tCO2e)": 121.57, "Overstatement Variance": 108.97},
    {"Month": "Dec 2025", "Green Share (%)": 58, "Spend-Based (tCO2e)": 237.76, "ROCL Method (tCO2e)": 113.87, "Overstatement Variance": 123.89},
    {"Month": "Jan 2026", "Green Share (%)": 64, "Spend-Based (tCO2e)": 244.99, "ROCL Method (tCO2e)": 106.17, "Overstatement Variance": 138.82},
    {"Month": "Feb 2026", "Green Share (%)": 70, "Spend-Based (tCO2e)": 252.21, "ROCL Method (tCO2e)": 98.47, "Overstatement Variance": 153.74},
    {"Month": "Mar 2026", "Green Share (%)": 76, "Spend-Based (tCO2e)": 259.44, "ROCL Method (tCO2e)": 90.76, "Overstatement Variance": 168.68},
]

# Header
st.markdown(
    """
    <div class="rocl-header">
        <h1 style="margin:0; font-size:1.7rem;">Real-Time Operational Carbon Ledger (ROCL)</h1>
        <p style="margin:6px 0 0; opacity:0.92;">
            Stop Penalizing Green Purchases in Scope 3 Supply Chains · Interactive Prototype
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

mode = st.radio(
    "Choose Demo Mode:",
    ["1. Paper Benchmark (Apr 2025 – Mar 2026)", "2. Live Custom Calculator (Any Numbers)"],
    horizontal=True,
)

# ---------------------------------------------------------
# MODE 1: FIXED PAPER SIMULATION
# ---------------------------------------------------------
if mode.startswith("1."):
    st.markdown('<div class="rocl-card">', unsafe_allow_html=True)
    st.subheader("12-Month Calibrated Simulation (Paper Dataset)")

    df_paper = pd.DataFrame(PAPER_SIMULATION)
    st.line_chart(df_paper.set_index("Month")[["Spend-Based (tCO2e)", "ROCL Method (tCO2e)"]], height=250)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Spend-Based 12M Total", "2,636.40 tCO₂e", "Mean: 219.70")
    c2.metric("ROCL 12M Total", "1,597.43 tCO₂e", "Mean: 133.09")
    c3.metric("Total Overstatement", "+1,038.97 tCO₂e", "+65.0% Green Penalty")
    c4.metric("Paired t-Test (df = 11)", "t = 5.5753", "p = 0.000166 (r = -1.00)")

    st.dataframe(df_paper, use_container_width=True, hide_index=True)
    st.caption("Note: Simulated dataset used due to confidential corporate ERP access constraints.")
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# MODE 2: DYNAMIC CUSTOM CALCULATOR (ANY NUMBERS)
# ---------------------------------------------------------
else:
    st.markdown('<div class="rocl-card">', unsafe_allow_html=True)
    st.subheader("Test ROCL on Any Operational Numbers (Live Calculation)")
    st.write("Enter any quantities, prices, and green share below—both methods recalculate immediately:")

    col_in1, col_in2, col_in3 = st.columns(3)

    with col_in1:
        st.markdown("**1. Smart Meters (Electricity — kWh)**")
        kwh_qty = st.number_input("Total Electricity (kWh)", min_value=0.0, value=100000.0, step=5000.0)
        std_tariff = st.number_input("Standard Tariff (₹/kWh)", min_value=0.1, value=8.0, step=0.5)
        cea_ef = st.number_input("CEA Grid Factor (kg CO₂e/kWh)", min_value=0.0, value=0.727, step=0.01, format="%.3f")

    with col_in2:
        st.markdown("**2. Goods Receipt Notes (Materials — kg)**")
        mat_qty = st.number_input("Material Purchased (kg)", min_value=0.0, value=50000.0, step=2500.0)
        std_mat_price = st.number_input("Standard Material Price (₹/kg)", min_value=0.1, value=60.0, step=5.0)
        mat_ef = st.number_input("Standard Material Factor (kg CO₂e/kg)", min_value=0.0, value=1.80, step=0.1)

    with col_in3:
        st.markdown("**3. GST E-Way Bills (Freight — t-km)**")
        tkm_qty = st.number_input("Freight Activity (t-km)", min_value=0.0, value=40000.0, step=2000.0)
        std_freight_rate = st.number_input("Standard Freight Rate (₹/t-km)", min_value=0.1, value=5.0, step=0.5)
        freight_ef = st.number_input("Freight Factor (kg CO₂e/t-km)", min_value=0.0, value=0.12, step=0.01)

    st.markdown("---")
    s1, s2, s3 = st.columns(3)
    with s1:
        green_share_pct = st.slider("Green Procurement Share (%)", 0, 100, 45, step=5)
    with s2:
        green_premium_pct = st.slider("Green Price Premium (%)", 0, 50, 20, step=1)
    with s3:
        green_carbon_cut_pct = st.slider("Physical Carbon Reduction of Green Input (%)", 0, 100, 75, step=5)

    g_share = green_share_pct / 100.0
    g_prem = green_premium_pct / 100.0
    g_cut = green_carbon_cut_pct / 100.0

    # Standard baseline spend & monetary emission factor (tCO2e per ₹ Lakh)
    base_spend = (kwh_qty * std_tariff) + (mat_qty * std_mat_price) + (tkm_qty * std_freight_rate)
    base_physical_tco2e = ((kwh_qty * cea_ef) + (mat_qty * mat_ef) + (tkm_qty * freight_ef)) / 1000.0
    monetary_ef_per_rupee = base_physical_tco2e / base_spend if base_spend > 0 else 0.0

    # Actual spend with green price premium applied to the green share
    actual_spend = base_spend * ((1 - g_share) + g_share * (1 + g_prem))
    spend_based_tco2e = actual_spend * monetary_ef_per_rupee

    # ROCL physical carbon (green share reduces physical emissions by g_cut)
    rocl_tco2e = base_physical_tco2e * ((1 - g_share) + g_share * (1 - g_cut))

    # Separated Green Price Variance in Rupees: sum(Q_i * (P_green,i - P_std,i))
    green_price_variance_inr = actual_spend - base_spend
    overstatement_tco2e = spend_based_tco2e - rocl_tco2e
    overstatement_pct = ((spend_based_tco2e - rocl_tco2e) / rocl_tco2e * 100.0) if rocl_tco2e > 0 else 0.0

    st.markdown("### Live Results")
    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Spend-Based Carbon", f"{spend_based_tco2e:.2f} tCO₂e", f"Spend: ₹{actual_spend:,.0f}")
    r2.metric("ROCL Physical Carbon", f"{rocl_tco2e:.2f} tCO₂e", f"Green Share: {green_share_pct}%")
    r3.metric("Carbon Overstatement", f"{overstatement_tco2e:+.2f} tCO₂e", f"{overstatement_pct:+.1f}% vs. ROCL")
    r4.metric("Green Price Variance Account", f"₹{green_price_variance_inr:,.0f}", "0.00 tCO₂e Carbon Penalty")

    # Dynamic 12-step trajectory preview using the user's custom parameters
    step_rows = []
    for m in range(1, 13):
        m_share = min(1.0, (m / 12.0) * g_share * 1.5)
        m_spend = base_spend * ((1 - m_share) + m_share * (1 + g_prem))
        m_sb = m_spend * monetary_ef_per_rupee
        m_rocl = base_physical_tco2e * ((1 - m_share) + m_share * (1 - g_cut))
        step_rows.append({
            "Period": f"Month {m}",
            "Green Share (%)": round(m_share * 100, 1),
            "Spend-Based (tCO2e)": round(m_sb, 2),
            "ROCL Physical (tCO2e)": round(m_rocl, 2),
            "Overstatement (tCO2e)": round(m_sb - m_rocl, 2),
        })

    df_custom = pd.DataFrame(step_rows)
    st.line_chart(df_custom.set_index("Period")[["Spend-Based (tCO2e)", "ROCL Physical (tCO2e)"]], height=240)
    st.dataframe(df_custom, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)