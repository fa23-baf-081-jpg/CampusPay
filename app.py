
import streamlit as st
import pandas as pd
from datetime import datetime
import uuid

st.set_page_config(
    page_title="CampusPay | Digital Finance",
    page_icon="💳",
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
.stApp {background:#0B0B0D;color:#F7F3E8;}
[data-testid="stHeader"] {background:#0B0B0D;}
.block-container {padding-top:1.5rem;max-width:1400px;}
h1,h2,h3,h4,h5,p,label {color:#F7F3E8;}
[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#101012,#252117);
    border-right:1px solid #8E743A;
}
[data-testid="stSidebar"] * {color:#F7F3E8;}
div[data-testid="stMetric"] {
    background:#19191B;
    border:1px solid #8E743A;
    border-radius:14px;
    padding:16px;
}
div[data-testid="stMetricValue"] {color:#F0CF78;}
div[data-testid="stMetricLabel"] {color:#D6CBAF;}
.stButton > button,.stFormSubmitButton > button {
    background:#D8B45A;
    color:#111;
    border:1px solid #D8B45A;
    border-radius:10px;
    font-weight:bold;
}
.stButton > button:hover,.stFormSubmitButton > button:hover {
    background:#F0CF78;color:#111;
}
.stTextInput input,.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    background:#202023;color:white;
}
.hero {
    padding:28px;
    border-radius:20px;
    background:linear-gradient(110deg,#101012,#302716);
    border:1px solid #D8B45A;
    margin-bottom:22px;
}
.hero h1 {color:white;}
.hero h3 {color:#F0CF78;}
</style>
""", unsafe_allow_html=True)

# ---------------- INITIAL DATA ----------------
def initial_transactions():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    return pd.DataFrame([
        {"ID":"CP-1001","Date":now,"Type":"Payment",
         "Description":"Campus Cafe","Category":"Food",
         "Amount":450.0,"Status":"Completed"},
        {"ID":"CP-1002","Date":now,"Type":"Payment",
         "Description":"University Bookshop","Category":"Stationery",
         "Amount":850.0,"Status":"Completed"},
        {"ID":"CP-1003","Date":now,"Type":"Transfer In",
         "Description":"Received from Hafiz","Category":"Transfer",
         "Amount":500.0,"Status":"Completed"},
        {"ID":"CP-1004","Date":now,"Type":"Payment",
         "Description":"Photocopy Centre","Category":"Education",
         "Amount":200.0,"Status":"Completed"}
    ])

if "balance" not in st.session_state:
    st.session_state.balance = 5000.0

if "transactions" not in st.session_state:
    st.session_state.transactions = initial_transactions()

if "merchant_sales" not in st.session_state:
    st.session_state.merchant_sales = 1500.0

if "loans" not in st.session_state:
    st.session_state.loans = pd.DataFrame([
        {
            "Loan ID":"CP-L1001",
            "Borrower":"Ahmed Traders",
            "Purpose":"Business Expansion",
            "Requested":500000,
            "Funded":250000,
            "Rate":15.0,
            "Months":12,
            "Risk":"Medium",
            "Status":"Partially Funded"
        },
        {
            "Loan ID":"CP-L1002",
            "Borrower":"Ali Tech Solutions",
            "Purpose":"Working Capital",
            "Requested":300000,
            "Funded":100000,
            "Rate":12.0,
            "Months":10,
            "Risk":"Low",
            "Status":"Partially Funded"
        },
        {
            "Loan ID":"CP-L1003",
            "Borrower":"Future Store",
            "Purpose":"Inventory Purchase",
            "Requested":200000,
            "Funded":0,
            "Rate":18.0,
            "Months":8,
            "Risk":"High",
            "Status":"Open"
        }
    ])

if "investments" not in st.session_state:
    st.session_state.investments = []

if "applications" not in st.session_state:
    st.session_state.applications = []

# ---------------- FUNCTIONS ----------------
def add_transaction(tx_type, description, category, amount):
    new_row = {
        "ID":f"CP-{uuid.uuid4().hex[:6].upper()}",
        "Date":datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Type":tx_type,
        "Description":description,
        "Category":category,
        "Amount":float(amount),
        "Status":"Completed"
    }
    st.session_state.transactions = pd.concat(
        [pd.DataFrame([new_row]),st.session_state.transactions],
        ignore_index=True
    )

def calculate_emi(principal, annual_rate, months):
    monthly_rate = annual_rate / 1200
    if monthly_rate == 0:
        return principal / months
    return (
        principal * monthly_rate *
        (1 + monthly_rate) ** months /
        ((1 + monthly_rate) ** months - 1)
    )

def calculate_risk(income, loan, years, history):
    score = 40
    if income >= loan * 0.25:
        score += 25
    elif income >= loan * 0.15:
        score += 15
    if years >= 3:
        score += 20
    elif years >= 1:
        score += 10
    if history == "Good":
        score += 15
    elif history == "Average":
        score += 8
    return min(score,100)

def risk_category(score):
    if score >= 75:
        return "Low"
    if score >= 50:
        return "Medium"
    return "High"

# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
<h1>💳 CampusPay</h1>
<h3>Pay Smart. Spend Better. Finance Smarter.</h3>
<p>Digital Wallet, P2P Lending and Business Financing Platform.</p>
</div>
""",unsafe_allow_html=True)

st.warning(
    "Educational prototype only. All balances, loans, investments "
    "and transactions are simulated. No real money is transferred. "
    "This is not financial advice."
)

# ---------------- NAVIGATION ----------------
with st.sidebar:
    st.header("💳 CampusPay")
    st.caption("BLACK & GOLD EDITION")
    st.write("**Digital Finance Platform**")
    page = st.radio("Navigation",[
        "Home Dashboard",
        "Student Wallet",
        "Payments & Transfers",
        "Analytics & Merchant",
        "Borrower Loan Application",
        "Investor Marketplace",
        "Repayment Tracking",
        "Revenue Simulator"
    ])
    st.divider()
    st.metric("Demo Wallet Balance",f"Rs. {st.session_state.balance:,.2f}")
    st.caption("COMSATS – Demo Campus")

# ---------------- HOME DASHBOARD ----------------
if page == "Home Dashboard":
    st.subheader("CampusPay Overview")

    loans = st.session_state.loans
    tx = st.session_state.transactions

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Wallet Balance",f"Rs. {st.session_state.balance:,.0f}")
    c2.metric("Wallet Transactions",len(tx))
    c3.metric("Loan Requests",len(loans))
    c4.metric("Total Loan Funding",
              f"Rs. {loans['Funded'].sum():,.0f}")

    st.markdown("### Two Financial Services in One Platform")
    left,right = st.columns(2)
    left.info(
        "**Digital Wallet**\n\n"
        "Student payments, QR merchant payments, "
        "money transfers and expense tracking."
    )
    right.info(
        "**P2P Lending**\n\n"
        "Business loan applications, investor funding, "
        "risk assessment and repayment tracking."
    )

    st.markdown("### Recent Wallet Transactions")
    st.dataframe(tx.head(5),use_container_width=True,hide_index=True)

    st.markdown("### Available Business Loans")
    st.dataframe(loans,use_container_width=True,hide_index=True)

# ---------------- STUDENT WALLET ----------------
elif page == "Student Wallet":
    st.subheader("Student Wallet Dashboard")

    tx = st.session_state.transactions
    spent = tx.loc[
        tx["Type"].isin(["Payment","Transfer Out"]),
        "Amount"
    ].sum()

    c1,c2,c3 = st.columns(3)
    c1.metric("Wallet Balance",f"Rs. {st.session_state.balance:,.2f}")
    c2.metric("Total Spending",f"Rs. {spent:,.2f}")
    c3.metric("Transactions",len(tx))

    st.markdown("### Add Demo Funds")
    st.caption("This is a simulated wallet top-up.")

    with st.form("topup_form"):
        amount = st.number_input(
            "Amount (PKR)",min_value=100.0,
            max_value=100000.0,value=1000.0,step=100.0
        )
        method = st.selectbox(
            "Funding Method",
            ["Bank Transfer (Simulation)","Cash Deposit (Simulation)"]
        )
        submit = st.form_submit_button("Add Demo Funds")

    if submit:
        st.session_state.balance += amount
        add_transaction("Top-up",method,"Wallet",amount)
        st.success(f"Rs. {amount:,.2f} added to demo wallet.")

    st.markdown("### Recent Transactions")
    st.dataframe(
        st.session_state.transactions.head(10),
        use_container_width=True,hide_index=True
    )

# ---------------- PAYMENTS & TRANSFERS ----------------
elif page == "Payments & Transfers":
    st.subheader("Payments & Transfers")
    left,right = st.columns(2)

    with left:
        st.markdown("### QR Merchant Payment")
        with st.form("merchant_form"):
            merchant = st.selectbox(
                "Select Merchant",
                ["Campus Cafe","University Bookshop",
                 "Photocopy Centre","Campus Stationery"]
            )
            category = st.selectbox(
                "Category",["Food","Stationery","Education","Other"]
            )
            amount = st.number_input(
                "Payment Amount (PKR)",
                min_value=1.0,max_value=50000.0,
                value=250.0,step=50.0
            )
            pay = st.form_submit_button("Scan QR & Pay")

        if pay:
            if amount > st.session_state.balance:
                st.error("Insufficient wallet balance.")
            else:
                st.session_state.balance -= amount
                st.session_state.merchant_sales += amount
                add_transaction("Payment",merchant,category,amount)
                st.success("Demo payment completed.")

    with right:
        st.markdown("### Student Transfer")
        with st.form("transfer_form"):
            recipient = st.selectbox(
                "Recipient",["Hafiz","Mubbara","Hamna","Ali"]
            )
            transfer = st.number_input(
                "Transfer Amount (PKR)",
                min_value=1.0,max_value=50000.0,
                value=300.0,step=50.0
            )
            note = st.text_input("Transfer Note",value="Shared lunch")
            send = st.form_submit_button("Send Demo Transfer")

        if send:
            if transfer > st.session_state.balance:
                st.error("Insufficient wallet balance.")
            else:
                st.session_state.balance -= transfer
                add_transaction(
                    "Transfer Out",f"{recipient}: {note}",
                    "Transfer",transfer
                )
                st.success("Demo transfer completed.")

    st.divider()
    st.markdown("### Split a Bill")
    a,b,c = st.columns(3)
    with a:
        bill = st.number_input(
            "Total Bill (PKR)",min_value=1.0,
            value=2400.0,step=100.0
        )
    with b:
        people = st.number_input(
            "Number of People",min_value=2,
            max_value=20,value=4,step=1
        )
    with c:
        st.metric("Each Person Pays",f"Rs. {bill/people:,.2f}")

# ---------------- ANALYTICS & MERCHANT ----------------
elif page == "Analytics & Merchant":
    st.subheader("Spending Analytics")

    tx = st.session_state.transactions
    expenses = tx[tx["Type"].isin(["Payment","Transfer Out"])]

    if not expenses.empty:
        summary = expenses.groupby(
            "Category",as_index=False
        )["Amount"].sum()
        st.markdown("### Spending by Category")
        st.bar_chart(summary.set_index("Category"))
    else:
        st.info("No expense transactions available.")

    st.markdown("### Transaction History")
    st.dataframe(tx,use_container_width=True,hide_index=True)

    st.divider()
    st.subheader("Campus Merchant Dashboard")
    a,b = st.columns(2)
    a.metric("Demo Sales Volume",
             f"Rs. {st.session_state.merchant_sales:,.2f}")
    b.metric("Assumed Merchant Fee (0.5%)",
             f"Rs. {st.session_state.merchant_sales*0.005:,.2f}")

# ---------------- BORROWER LOAN APPLICATION ----------------
elif page == "Borrower Loan Application":
    st.subheader("Business Loan Application")
    st.write("Apply for simulated business financing.")

    with st.form("loan_application"):
        borrower = st.text_input("Business / Borrower Name")
        purpose = st.selectbox(
            "Loan Purpose",
            ["Business Expansion","Working Capital",
             "Inventory Purchase","Equipment Purchase",
             "Startup Financing"]
        )
        loan = st.number_input(
            "Loan Amount (PKR)",min_value=10000,
            max_value=5000000,value=300000,step=10000
        )
        income = st.number_input(
            "Monthly Business Income (PKR)",
            min_value=0,max_value=10000000,
            value=100000,step=5000
        )
        years = st.number_input(
            "Years in Business",min_value=0,
            max_value=50,value=2
        )
        history = st.selectbox(
            "Credit History",["Good","Average","Poor"]
        )
        months = st.selectbox(
            "Loan Duration (Months)",[6,8,10,12,18,24]
        )
        rate = st.slider(
            "Illustrative Annual Interest Rate (%)",
            5.0,30.0,15.0,0.5
        )
        submit = st.form_submit_button("Assess Risk & Apply")

    if submit:
        if not borrower.strip():
            st.error("Enter business name.")
        elif income <= 0:
            st.error("Monthly income must be greater than zero.")
        else:
            score = calculate_risk(income,loan,years,history)
            risk = risk_category(score)
            emi = calculate_emi(loan,rate,months)

            new_loan = {
                "Loan ID":f"CP-L{uuid.uuid4().hex[:6].upper()}",
                "Borrower":borrower.strip(),
                "Purpose":purpose,
                "Requested":loan,
                "Funded":0,
                "Rate":rate,
                "Months":months,
                "Risk":risk,
                "Status":"Open"
            }

            st.session_state.loans = pd.concat(
                [st.session_state.loans,pd.DataFrame([new_loan])],
                ignore_index=True
            )
            st.session_state.applications.append(new_loan)

            st.success("Loan application submitted in simulation.")
            a,b,c = st.columns(3)
            a.metric("Risk Score",f"{score}/100")
            b.metric("Risk Category",risk)
            c.metric("Estimated Monthly EMI",f"Rs. {emi:,.2f}")

            st.caption(
                "This is an illustrative risk model, not a real credit assessment."
            )

    st.markdown("### Loan Applications")
    st.dataframe(
        st.session_state.loans,
        use_container_width=True,hide_index=True
    )

# ---------------- INVESTOR MARKETPLACE ----------------
elif page == "Investor Marketplace":
    st.subheader("Investor Marketplace")
    st.write("Individual and corporate investors can explore demo loan listings.")

    st.dataframe(
        st.session_state.loans,
        use_container_width=True,hide_index=True
    )

    loans = st.session_state.loans
    available_loans = loans[loans["Funded"] < loans["Requested"]]

    if not available_loans.empty:
        with st.form("investment_form"):
            loan_id = st.selectbox(
                "Select Loan",available_loans["Loan ID"].tolist()
            )
            investor_type = st.selectbox(
                "Investor Type",
                ["Individual Investor","Corporate Investor"]
            )
            investor = st.text_input("Investor Name")
            amount = st.number_input(
                "Investment Amount (PKR)",
                min_value=1000,max_value=1000000,
                value=10000,step=1000
            )
            invest = st.form_submit_button("Fund Loan (Simulation)")

        if invest:
            if not investor.strip():
                st.error("Enter investor name.")
            else:
                idx = st.session_state.loans.index[
                    st.session_state.loans["Loan ID"] == loan_id
                ][0]
                requested = st.session_state.loans.at[idx,"Requested"]
                funded = st.session_state.loans.at[idx,"Funded"]
                available = requested-funded

                if amount > available:
                    st.error(f"Only Rs. {available:,.0f} is available.")
                else:
                    st.session_state.loans.at[idx,"Funded"] = funded+amount

                    if funded+amount >= requested:
                        st.session_state.loans.at[idx,"Status"] = "Fully Funded"
                    else:
                        st.session_state.loans.at[idx,"Status"] = "Partially Funded"

                    st.session_state.investments.append({
                        "Investor":investor.strip(),
                        "Type":investor_type,
                        "Loan ID":loan_id,
                        "Amount (PKR)":amount,
                        "Date":datetime.now().strftime("%Y-%m-%d")
                    })
                    st.success("Investment recorded in simulation.")
                    st.rerun()

    st.markdown("### Investor Records")
    if st.session_state.investments:
        st.dataframe(
            pd.DataFrame(st.session_state.investments),
            use_container_width=True,hide_index=True
        )
    else:
        st.info("No demo investments recorded yet.")

# ---------------- REPAYMENT TRACKING ----------------
elif page == "Repayment Tracking":
    st.subheader("Loan Repayment Tracking")

    loans = st.session_state.loans
    loan_id = st.selectbox("Select Loan",loans["Loan ID"].tolist())
    selected = loans[loans["Loan ID"] == loan_id].iloc[0]

    principal = float(selected["Requested"])
    rate = float(selected["Rate"])
    months = int(selected["Months"])
    emi = calculate_emi(principal,rate,months)

    a,b,c = st.columns(3)
    a.metric("Loan Amount",f"Rs. {principal:,.0f}")
    b.metric("Monthly EMI",f"Rs. {emi:,.2f}")
    c.metric("Duration",f"{months} Months")

    balance = principal
    monthly_rate = rate/1200
    schedule = []

    for month in range(1,months+1):
        interest = balance*monthly_rate
        principal_paid = min(emi-interest,balance)
        balance = max(0,balance-principal_paid)
        schedule.append({
            "Month":month,
            "Principal":round(principal_paid,2),
            "Interest":round(interest,2),
            "Installment":round(principal_paid+interest,2),
            "Remaining Balance":round(balance,2)
        })

    df = pd.DataFrame(schedule)
    st.markdown("### Estimated Repayment Schedule")
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.line_chart(df.set_index("Month")[["Remaining Balance"]])

    st.caption("Illustrative repayment schedule only; no actual repayments occur.")

# ---------------- REVENUE SIMULATOR ----------------
elif page == "Revenue Simulator":
    st.subheader("CampusPay Revenue Simulator")

    business_type = st.selectbox(
        "Select Revenue Model",
        ["P2P Lending Platform Fee","Wallet Merchant Commission"]
    )

    if business_type == "P2P Lending Platform Fee":
        a,b,c = st.columns(3)
        with a:
            loans_per_month = st.number_input(
                "Loans Funded Per Month",1,1000,20
            )
        with b:
            average_loan = st.number_input(
                "Average Loan Size (PKR)",
                10000,10000000,300000,step=10000
            )
        with c:
            fee = st.slider("Platform Fee (%)",0.5,5.0,2.0,0.5)

        costs = st.number_input(
            "Monthly Operating Costs (PKR)",
            0,10000000,75000,step=5000
        )

        volume = loans_per_month*average_loan
        revenue = volume*fee/100
        contribution = revenue-costs

    else:
        a,b,c = st.columns(3)
        with a:
            merchants = st.number_input(
                "Active Merchants",1,10000,20
            )
        with b:
            daily_tx = st.number_input(
                "Transactions Per Merchant Daily",1,1000,50
            )
        with c:
            average_value = st.number_input(
                "Average Transaction Value (PKR)",
                10,100000,300,step=50
            )

        fee = st.slider("Merchant Commission (%)",0.1,2.0,0.5,0.1)
        costs = st.number_input(
            "Monthly Operating Costs (PKR)",
            0,10000000,60000,step=5000
        )

        volume = merchants*daily_tx*30*average_value
        revenue = volume*fee/100
        contribution = revenue-costs

    x,y,z = st.columns(3)
    x.metric("Monthly Transaction / Loan Volume",f"Rs. {volume:,.0f}")
    y.metric("Estimated Revenue",f"Rs. {revenue:,.0f}")
    z.metric(
        "Estimated Contribution",
        f"Rs. {contribution:,.0f}",
        delta="Surplus" if contribution >= 0 else "Shortfall"
    )

    chart = pd.DataFrame({
        "Category":["Revenue","Operating Costs","Contribution"],
        "Amount":[revenue,costs,contribution]
    })
    st.markdown("### Revenue Analysis")
    st.bar_chart(chart.set_index("Category"))

    st.markdown("### Calculation")
    st.write(f"Monthly volume = Rs. {volume:,.2f}")
    st.write(f"Platform revenue = Rs. {revenue:,.2f}")
    st.write(f"Contribution = Rs. {contribution:,.2f}")

# ---------------- FOOTER ----------------
st.divider()
st.caption(
    "CampusPay | Digital Wallet + P2P Lending | "
    "Financial Innovation & Technology | Academic Prototype"
)
