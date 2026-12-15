import streamlit as st
import pandas as pd
from datetime import datetime
import uuid

st.set_page_config(
    page_title="CampusPay | Student Digital Wallet",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .main {background-color: #f7f9fc;}
    .block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
    div[data-testid="stMetric"] {
        background: white; padding: 16px; border-radius: 12px;
        border: 1px solid #e8edf5;
    }
    .hero {
        padding: 22px; border-radius: 16px; color: white;
        background: linear-gradient(110deg, #102a43, #167d9a);
        margin-bottom: 18px;
    }
    .small-note {color: #526477; font-size: 0.9rem;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>💳 CampusPay</h1>
  <h3>Pay Smart. Spend Better. Live Cashless.</h3>
  <p>Smart digital payments and expense management for university communities.</p>
</div>
""", unsafe_allow_html=True)

st.warning(
    "Educational prototype only. All balances, payments and transactions are simulated. "
    "This app does not connect to banks, Raast, cards or real payment networks and is not financial advice."
)

def initial_transactions():
    now = datetime.now()
    rows = [
        {"id": "CP-1001", "date": now.strftime("%Y-%m-%d %H:%M"), "type": "Payment",
         "description": "Campus Cafe", "category": "Food", "amount": 450.0, "status": "Completed"},
        {"id": "CP-1002", "date": now.strftime("%Y-%m-%d %H:%M"), "type": "Payment",
         "description": "University Bookshop", "category": "Stationery", "amount": 850.0, "status": "Completed"},
        {"id": "CP-1003", "date": now.strftime("%Y-%m-%d %H:%M"), "type": "Transfer In",
         "description": "Received from Hafiz", "category": "Transfer", "amount": 500.0, "status": "Completed"},
        {"id": "CP-1004", "date": now.strftime("%Y-%m-%d %H:%M"), "type": "Payment",
         "description": "Photocopy Centre", "category": "Education", "amount": 200.0, "status": "Completed"},
    ]
    return pd.DataFrame(rows)

if "balance" not in st.session_state:
    st.session_state.balance = 5000.0
if "transactions" not in st.session_state:
    st.session_state.transactions = initial_transactions()
if "merchant_sales" not in st.session_state:
    st.session_state.merchant_sales = 1500.0

def add_transaction(tx_type, description, category, amount, status="Completed"):
    new_row = {
        "id": f"CP-{uuid.uuid4().hex[:6].upper()}",
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "type": tx_type,
        "description": description,
        "category": category,
        "amount": float(amount),
        "status": status,
    }
    st.session_state.transactions = pd.concat(
        [pd.DataFrame([new_row]), st.session_state.transactions],
        ignore_index=True
    )

with st.sidebar:
    st.header("CampusPay Menu")
    st.write("**Demo student:** Saqib (Sample Account)")
    st.caption("University: COMSATS – Demo Campus")
    page = st.radio(
        "Navigate",
        ["Student Wallet", "Payments & Transfers", "Analytics & Merchant", "Revenue Simulator"],
    )
    st.divider()
    st.metric("Available Demo Balance", f"Rs. {st.session_state.balance:,.2f}")
    st.caption("Sample data resets when the app session restarts.")

if page == "Student Wallet":
    st.subheader("Student Wallet Dashboard")
    c1, c2, c3 = st.columns(3)
    c1.metric("Wallet Balance", f"Rs. {st.session_state.balance:,.2f}")
    tx = st.session_state.transactions
    spent = tx.loc[tx["type"].isin(["Payment", "Transfer Out"]), "amount"].sum()
    c2.metric("Total Spending", f"Rs. {spent:,.2f}")
    c3.metric("Transactions", int(len(tx)))

    st.markdown("### Add Demo Funds")
    st.caption("This only increases the simulated balance; no real money is deposited.")
    with st.form("add_funds_form"):
        topup = st.number_input("Amount to add (PKR)", min_value=100.0, max_value=100000.0,
                                value=1000.0, step=100.0)
        topup_method = st.selectbox("Demo funding method", ["Bank transfer (simulation)", "Cash deposit (simulation)"])
        submitted = st.form_submit_button("Add Demo Funds", type="primary")
        if submitted:
            st.session_state.balance += topup
            add_transaction("Top-up", f"Demo top-up via {topup_method}", "Wallet", topup)
            st.success(f"Rs. {topup:,.2f} added to your demo wallet.")

    st.markdown("### Recent Transactions")
    st.dataframe(
        st.session_state.transactions.head(8),
        use_container_width=True,
        hide_index=True,
    )

elif page == "Payments & Transfers":
    st.subheader("Make a Campus Payment")
    left, right = st.columns(2)

    with left:
        st.markdown("#### QR Merchant Payment (Simulation)")
        with st.form("merchant_payment_form"):
            merchant = st.selectbox(
                "Select campus merchant",
                ["Campus Cafe", "University Bookshop", "Photocopy Centre", "Campus Stationery"]
            )
            category = st.selectbox("Expense category", ["Food", "Stationery", "Education", "Other"])
            amount = st.number_input("Payment amount (PKR)", min_value=1.0, max_value=50000.0,
                                     value=250.0, step=50.0)
            confirm = st.form_submit_button("Scan QR & Pay (Simulated)", type="primary")
            if confirm:
                if amount > st.session_state.balance:
                    st.error("Insufficient demo wallet balance.")
                else:
                    st.session_state.balance -= amount
                    st.session_state.merchant_sales += amount
                    add_transaction("Payment", merchant, category, amount)
                    st.success(f"Payment of Rs. {amount:,.2f} to {merchant} completed in simulation.")

    with right:
        st.markdown("#### Student-to-Student Transfer")
        with st.form("transfer_form"):
            recipient = st.selectbox("Select recipient", ["Hafiz", "Mubbara", "Hamna", "Ali"])
            transfer_amount = st.number_input("Transfer amount (PKR)", min_value=1.0,
                                              max_value=50000.0, value=300.0, step=50.0)
            transfer_note = st.text_input("Transfer note", value="Shared lunch")
            transfer_submit = st.form_submit_button("Send Demo Transfer")
            if transfer_submit:
                if transfer_amount > st.session_state.balance:
                    st.error("Insufficient demo wallet balance.")
                else:
                    st.session_state.balance -= transfer_amount
                    add_transaction("Transfer Out", f"{recipient}: {transfer_note}", "Transfer", transfer_amount)
                    st.success(f"Rs. {transfer_amount:,.2f} sent to {recipient} in simulation.")

    st.divider()
    st.markdown("### Split a Bill")
    col1, col2, col3 = st.columns(3)
    with col1:
        bill_total = st.number_input("Total bill (PKR)", min_value=1.0, value=2400.0, step=100.0)
    with col2:
        people = st.number_input("Number of people", min_value=2, max_value=20, value=4, step=1)
    with col3:
        st.metric("Each person pays", f"Rs. {bill_total / people:,.2f}")
    st.caption("Bill splitting is a calculator demonstration; it does not automatically request money.")

elif page == "Analytics & Merchant":
    st.subheader("Spending Analytics")
    tx = st.session_state.transactions.copy()
    expense = tx[tx["type"].isin(["Payment", "Transfer Out"])]

    if not expense.empty:
        category_summary = expense.groupby("category", as_index=False)["amount"].sum()
        category_summary = category_summary.sort_values("amount", ascending=False)
        st.markdown("#### Spending by Category")
        st.bar_chart(category_summary.set_index("category"))
        st.markdown("#### Transaction History")
        st.dataframe(tx, use_container_width=True, hide_index=True)
    else:
        st.info("No expense transactions are available yet.")

    st.divider()
    st.subheader("Campus Merchant Dashboard")
    m1, m2 = st.columns(2)
    m1.metric("Demo Sales Volume", f"Rs. {st.session_state.merchant_sales:,.2f}")
    m2.metric("Assumed Merchant Fee (0.5%)",
              f"Rs. {st.session_state.merchant_sales * 0.005:,.2f}")
    st.caption("Merchant fee is an academic assumption, not an actual fee charged by a payment provider.")

elif page == "Revenue Simulator":
    st.subheader("CampusPay Revenue Model")
    st.write("Estimate platform revenue using hypothetical merchant transaction activity.")

    c1, c2, c3 = st.columns(3)
    with c1:
        merchants = st.number_input("Active campus merchants", min_value=1, max_value=10000, value=20, step=1)
    with c2:
        daily_tx = st.number_input("Transactions per merchant per day", min_value=1, max_value=1000, value=50, step=1)
    with c3:
        avg_value = st.number_input("Average transaction value (PKR)", min_value=10.0,
                                    max_value=100000.0, value=300.0, step=50.0)

    fee_rate = st.slider("Merchant commission rate (%)", min_value=0.1, max_value=2.0,
                         value=0.5, step=0.1)
    operating_cost = st.number_input("Estimated monthly operating costs (PKR)",
                                     min_value=0.0, max_value=10000000.0,
                                     value=60000.0, step=5000.0)

    monthly_transactions = merchants * daily_tx * 30
    monthly_volume = monthly_transactions * avg_value
    revenue = monthly_volume * (fee_rate / 100)
    contribution = revenue - operating_cost

    r1, r2, r3 = st.columns(3)
    r1.metric("Monthly Transaction Volume", f"Rs. {monthly_volume:,.0f}")
    r2.metric("Estimated Monthly Revenue", f"Rs. {revenue:,.0f}")
    r3.metric("Estimated Contribution", f"Rs. {contribution:,.0f}",
              delta=f"{'Surplus' if contribution >= 0 else 'Shortfall'}")

    chart_data = pd.DataFrame({
        "Item": ["Revenue", "Operating Costs", "Contribution"],
        "Amount (PKR)": [revenue, operating_cost, contribution],
    })
    st.markdown("#### Monthly Revenue Simulation")
    st.bar_chart(chart_data.set_index("Item"))

    st.markdown("#### Calculation")
    st.write(f"- Monthly transactions = {merchants:,} × {daily_tx:,} × 30 = **{monthly_transactions:,.0f}**")
    st.write(f"- Monthly transaction value = {monthly_transactions:,.0f} × Rs. {avg_value:,.2f} = **Rs. {monthly_volume:,.2f}**")
    st.write(f"- Platform revenue = Rs. {monthly_volume:,.2f} × {fee_rate:.1f}% = **Rs. {revenue:,.2f}**")
    st.write(f"- Contribution = Revenue − Operating costs = **Rs. {contribution:,.2f}**")

st.divider()
st.caption("CampusPay | Financial Innovation and Technology | Academic prototype | No real funds or live payment processing.")
