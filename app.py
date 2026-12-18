
import streamlit as st
import pandas as pd
from datetime import datetime
import uuid

st.set_page_config(
    page_title="CampusPay | P2P Lending",
    page_icon="💰",
    layout="wide"
)

# ---------------- BLACK & GOLD DESIGN ----------------
st.markdown("""
<style>
:root {
    --gold: #D8B45A;
    --bright: #F0CF78;
    --black: #0B0B0D;
    --panel: #19191B;
    --white: #F7F3E8;
}
.stApp {background: var(--black); color: var(--white);}
[data-testid="stHeader"] {background: #0B0B0D;}
.block-container {padding-top: 1.5rem; max-width: 1400px;}
h1, h2, h3, h4, p, label {color: var(--white);}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101012, #252117);
    border-right: 1px solid #8E743A;
}
[data-testid="stSidebar"] * {color: var(--white);}
div[data-testid="stMetric"] {
    background: var(--panel);
    border: 1px solid #8E743A;
    border-radius: 14px;
    padding: 16px;
}
div[data-testid="stMetricLabel"] {color: #D6CBAF;}
div[data-testid="stMetricValue"] {color: var(--bright);}
.stButton > button, .stFormSubmitButton > button {
    background: var(--gold);
    color: #111;
    border: 1px solid var(--gold);
    border-radius: 10px;
    font-weight: bold;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    background: var(--bright);
    color: #111;
}
.stTextInput input, .stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    background: #202023;
    color: white;
}
.hero {
    padding: 28px;
    border-radius: 20px;
    background: linear-gradient(110deg, #101012, #302716);
    border: 1px solid #D8B45A;
    margin-bottom: 22px;
}
.hero h1 {color: white; margin-bottom: 5px;}
.hero h3 {color: #F0CF78;}
.small-note {color: #C5BEAD;}
</style>
""", unsafe_allow_html=True)

# ---------------- SAMPLE DATA ----------------
if "loans" not in st.session_state:
    st.session_state.loans = pd.DataFrame([
        {
            "Loan ID": "CP-1001",
            "Borrower": "Ahmed Traders",
            "Purpose": "Business Expansion",
            "Requested (PKR)": 500000,
            "Funded (PKR)": 250000,
            "Rate (%)": 15.0,
            "Duration (Months)": 12,
            "Risk": "Medium",
            "Status": "Partially Funded"
        },
        {
            "Loan ID": "CP-1002",
            "Borrower": "Ali Tech Solutions",
            "Purpose": "Working Capital",
            "Requested (PKR)": 300000,
            "Funded (PKR)": 100000,
            "Rate (%)": 12.0,
            "Duration (Months)": 10,
            "Risk": "Low",
            "Status": "Partially Funded"
        },
        {
            "Loan ID": "CP-1003",
            "Borrower": "Future Store",
            "Purpose": "Inventory Purchase",
            "Requested (PKR)": 200000,
            "Funded (PKR)": 0,
            "Rate (%)": 18.0,
            "Duration (Months)": 8,
            "Risk": "High",
            "Status": "Open"
        }
    ])

if "applications" not in st.session_state:
    st.session_state.applications = []

if "investments" not in st.session_state:
    st.session_state.investments = []

if "repayments" not in st.session_state:
    st.session_state.repayments = []

# ---------------- CALCULATIONS ----------------
def calculate_emi(principal, annual_rate, months):
    monthly_rate = annual_rate / 1200
    if monthly_rate == 0:
        return principal / months
    return (
        principal * monthly_rate *
        (1 + monthly_rate) ** months
        / ((1 + monthly_rate) ** months - 1)
    )

def calculate_risk(score):
    if score >= 75:
        return "Low"
    elif score >= 50:
        return "Medium"
    return "High"

def risk_score(income, loan_amount, business_years, credit_history):
    score = 40
    if income >= loan_amount * 0.25:
        score += 25
    elif income >= loan_amount * 0.15:
        score += 15

    if business_years >= 3:
        score += 20
    elif business_years >= 1:
        score += 10

    if credit_history == "Good":
        score += 15
    elif credit_history == "Average":
        score += 8

    return min(score, 100)

# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <h1>💰 CampusPay</h1>
    <h3>P2P Lending & Business Financing Platform</h3>
    <p>Connecting Borrowers, Individual Investors and Corporate Investors.</p>
</div>
""", unsafe_allow_html=True)

st.warning(
    "Educational prototype only. All borrowers, investments and repayments "
    "are simulated. No real money is transferred. This is not financial advice."
)

# ---------------- NAVIGATION ----------------
with st.sidebar:
    st.header("💰 CampusPay")
    st.caption("BLACK & GOLD EDITION")
    st.write("**P2P Lending Platform**")
    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Apply for Loan",
            "Investor Marketplace",
            "Repayment Tracking",
            "Revenue Simulator"
        ]
    )
    st.divider()
    st.caption("Academic Project | Financial Innovation & Technology")

# ---------------- DASHBOARD ----------------
if page == "Dashboard":
    st.subheader("Platform Dashboard")

    loans = st.session_state.loans
    total_requested = loans["Requested (PKR)"].sum()
    total_funded = loans["Funded (PKR)"].sum()
    remaining = total_requested - total_funded

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Loan Requests", f"Rs. {total_requested:,.0f}")
    c2.metric("Total Funded", f"Rs. {total_funded:,.0f}")
    c3.metric("Remaining Funding", f"Rs. {remaining:,.0f}")
    c4.metric("Loan Listings", len(loans))

    st.markdown("### How CampusPay Works")
    a, b, c = st.columns(3)
    a.info("**1. Borrowers**\n\nApply for business financing.")
    b.info("**2. Investors**\n\nReview and fund loan listings.")
    c.info("**3. Repayments**\n\nTrack simulated monthly repayments.")

    st.markdown("### Available Loan Listings")
    st.dataframe(loans, use_container_width=True, hide_index=True)

    st.markdown("### Funding Overview")
    chart = loans[["Borrower", "Requested (PKR)", "Funded (PKR)"]]
    st.bar_chart(chart.set_index("Borrower"))

# ---------------- LOAN APPLICATION ----------------
elif page == "Apply for Loan":
    st.subheader("Borrower Loan Application")
    st.write("Enter sample business details to calculate an estimated risk score.")

    with st.form("loan_application"):
        borrower = st.text_input("Business / Borrower Name")
        purpose = st.selectbox(
            "Loan Purpose",
            ["Business Expansion", "Working Capital", "Inventory Purchase",
             "Equipment Purchase", "Startup Financing"]
        )
        loan_amount = st.number_input(
            "Requested Loan Amount (PKR)",
            min_value=10000, max_value=5000000,
            value=300000, step=10000
        )
        monthly_income = st.number_input(
            "Estimated Monthly Business Income (PKR)",
            min_value=0, max_value=10000000,
            value=100000, step=5000
        )
        business_years = st.number_input(
            "Years in Business",
            min_value=0, max_value=50, value=2
        )
        credit_history = st.selectbox(
            "Credit History", ["Good", "Average", "Poor"]
        )
        duration = st.selectbox(
            "Loan Duration (Months)", [6, 8, 10, 12, 18, 24]
        )
        annual_rate = st.slider(
            "Illustrative Annual Interest Rate (%)",
            5.0, 30.0, 15.0, 0.5
        )

        submitted = st.form_submit_button("Assess Risk & Submit Application")

    if submitted:
        if not borrower.strip():
            st.error("Please enter a borrower or business name.")
        elif monthly_income <= 0:
            st.error("Monthly income must be greater than zero.")
        else:
            score = risk_score(
                monthly_income, loan_amount,
                business_years, credit_history
            )
            risk = calculate_risk(score)
            emi = calculate_emi(loan_amount, annual_rate, duration)

            application = {
                "Loan ID": f"CP-{uuid.uuid4().hex[:6].upper()}",
                "Borrower": borrower.strip(),
                "Purpose": purpose,
                "Requested (PKR)": loan_amount,
                "Funded (PKR)": 0,
                "Rate (%)": annual_rate,
                "Duration (Months)": duration,
                "Risk": risk,
                "Status": "Open"
            }

            st.session_state.applications.append(application)
            st.session_state.loans = pd.concat(
                [
                    st.session_state.loans,
                    pd.DataFrame([application])
                ],
                ignore_index=True
            )

            st.success("Demo loan application submitted successfully!")
            x, y, z = st.columns(3)
            x.metric("Risk Score", f"{score}/100")
            y.metric("Risk Category", risk)
            z.metric("Estimated Monthly EMI", f"Rs. {emi:,.2f}")

            st.caption(
                "Risk score is an illustrative classroom formula, "
                "not a real credit assessment or lending decision."
            )

# ---------------- INVESTOR MARKETPLACE ----------------
elif page == "Investor Marketplace":
    st.subheader("Investor Marketplace")
    st.write("Explore sample business loan requests and simulate funding.")

    loans = st.session_state.loans
    st.dataframe(loans, use_container_width=True, hide_index=True)

    open_loans = loans[
        loans["Funded (PKR)"] < loans["Requested (PKR)"]
    ]

    if not open_loans.empty:
        with st.form("investment_form"):
            loan_ids = open_loans["Loan ID"].tolist()
            selected_id = st.selectbox("Select Loan", loan_ids)
            investor_type = st.selectbox(
                "Investor Type",
                ["Individual Investor", "Corporate Investor"]
            )
            investor_name = st.text_input("Investor Name")
            investment_amount = st.number_input(
                "Investment Amount (PKR)",
                min_value=1000, max_value=1000000,
                value=10000, step=1000
            )
            invest = st.form_submit_button("Fund Loan (Simulation)")

        if invest:
            if not investor_name.strip():
                st.error("Please enter investor name.")
            else:
                index = st.session_state.loans.index[
                    st.session_state.loans["Loan ID"] == selected_id
                ][0]

                requested = st.session_state.loans.at[
                    index, "Requested (PKR)"
                ]
                funded = st.session_state.loans.at[
                    index, "Funded (PKR)"
                ]
                available = requested - funded

                if investment_amount > available:
                    st.error(
                        f"Only Rs. {available:,.0f} funding is available."
                    )
                else:
                    st.session_state.loans.at[
                        index, "Funded (PKR)"
                    ] = funded + investment_amount

                    if funded + investment_amount >= requested:
                        st.session_state.loans.at[
                            index, "Status"
                        ] = "Fully Funded"
                    else:
                        st.session_state.loans.at[
                            index, "Status"
                        ] = "Partially Funded"

                    st.session_state.investments.append({
                        "Investor": investor_name.strip(),
                        "Type": investor_type,
                        "Loan ID": selected_id,
                        "Amount (PKR)": investment_amount,
                        "Date": datetime.now().strftime("%Y-%m-%d")
                    })

                    st.success("Investment simulated successfully!")
                    st.rerun()
    else:
        st.info("No loan listings are currently available.")

    st.markdown("### Investment Records")
    if st.session_state.investments:
        st.dataframe(
            pd.DataFrame(st.session_state.investments),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No demo investments have been recorded yet.")

# ---------------- REPAYMENT TRACKING ----------------
elif page == "Repayment Tracking":
    st.subheader("Loan Repayment Tracking")

    loans = st.session_state.loans
    if not loans.empty:
        loan_id = st.selectbox(
            "Select Loan",
            loans["Loan ID"].tolist()
        )
        selected = loans[loans["Loan ID"] == loan_id].iloc[0]

        principal = float(selected["Requested (PKR)"])
        rate = float(selected["Rate (%)"])
        months = int(selected["Duration (Months)"])
        emi = calculate_emi(principal, rate, months)

        c1, c2, c3 = st.columns(3)
        c1.metric("Loan Amount", f"Rs. {principal:,.0f}")
        c2.metric("Monthly EMI", f"Rs. {emi:,.2f}")
        c3.metric("Duration", f"{months} Months")

        st.markdown("### Illustrative Repayment Schedule")

        balance = principal
        monthly_rate = rate / 1200
        schedule = []

        for month in range(1, months + 1):
            interest = balance * monthly_rate
            principal_paid = min(emi - interest, balance)
            balance = max(0, balance - principal_paid)

            schedule.append({
                "Month": month,
                "Principal (PKR)": round(principal_paid, 2),
                "Interest (PKR)": round(interest, 2),
                "Installment (PKR)": round(principal_paid + interest, 2),
                "Remaining Balance (PKR)": round(balance, 2)
            })

        schedule_df = pd.DataFrame(schedule)
        st.dataframe(schedule_df, use_container_width=True, hide_index=True)
        st.line_chart(
            schedule_df.set_index("Month")[["Remaining Balance (PKR)"]]
        )

        st.caption(
            "This is an estimated schedule using a fixed-rate EMI formula. "
            "It does not represent an actual repayment obligation."
        )

# ---------------- REVENUE SIMULATOR ----------------
elif page == "Revenue Simulator":
    st.subheader("CampusPay Platform Revenue Simulator")
    st.write("Estimate hypothetical revenue from P2P lending activity.")

    c1, c2, c3 = st.columns(3)

    with c1:
        monthly_loans = st.number_input(
            "Loans Funded Per Month",
            min_value=1, max_value=1000, value=20
        )
    with c2:
        average_loan = st.number_input(
            "Average Loan Size (PKR)",
            min_value=10000, max_value=10000000,
            value=300000, step=10000
        )
    with c3:
        fee_rate = st.slider(
            "Platform Fee (%)",
            min_value=0.5, max_value=5.0,
            value=2.0, step=0.5
        )

    operating_cost = st.number_input(
        "Monthly Operating Costs (PKR)",
        min_value=0, max_value=10000000,
        value=75000, step=5000
    )

    total_volume = monthly_loans * average_loan
    revenue = total_volume * fee_rate / 100
    contribution = revenue - operating_cost

    a, b, c = st.columns(3)
    a.metric("Monthly Loan Volume", f"Rs. {total_volume:,.0f}")
    b.metric("Estimated Platform Revenue", f"Rs. {revenue:,.0f}")
    c.metric(
        "Estimated Contribution",
        f"Rs. {contribution:,.0f}",
        delta="Surplus" if contribution >= 0 else "Shortfall"
    )

    chart = pd.DataFrame({
        "Category": ["Platform Revenue", "Operating Costs", "Contribution"],
        "Amount (PKR)": [revenue, operating_cost, contribution]
    })

    st.markdown("### Revenue Analysis")
    st.bar_chart(chart.set_index("Category"))

    st.markdown("### Calculation")
    st.write(
        f"Loan volume = {monthly_loans} × Rs. {average_loan:,.0f} "
        f"= Rs. {total_volume:,.0f}"
    )
    st.write(
        f"Platform revenue = Rs. {total_volume:,.0f} × "
        f"{fee_rate}% = Rs. {revenue:,.0f}"
    )
    st.write(
        f"Contribution = Revenue − Costs = Rs. {contribution:,.0f}"
    )

    st.caption(
        "All fee rates and financial figures are academic assumptions, "
        "not actual market charges or guaranteed income."
    )

# ---------------- FOOTER ----------------
st.divider()
st.caption(
    "CampusPay | P2P Lending & Business Financing | "
    "Financial Innovation and Technology | Academic Prototype"
)
