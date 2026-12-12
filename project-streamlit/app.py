
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Initialize session state
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Title
st.title("💰 Personal Expense Tracker")
st.write("Track your daily expenses easily and manage your money!")

st.divider()

# Add Expense Section
st.header("➕ Add New Expense")

with st.form("expense_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        expense_name = st.text_input("Expense Name")

    with col2:
        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=10.0
        )

    with col3:
        category = st.selectbox(
            "Category",
            ["Food", "Travel", "Study"]
        )

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        if expense_name.strip() and amount > 0:
            st.session_state.expenses.append({
                "Expense Name": expense_name,
                "Amount": amount,
                "Category": category
            })
            st.success("Expense added successfully!")
        else:
            st.error("Please enter a valid name and amount.")

st.divider()

# View Expenses Section
st.header("📋 Your Expenses")

if st.session_state.expenses:

    df = pd.DataFrame(st.session_state.expenses)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # Total Spent
    total = df["Amount"].sum()

    st.divider()
    st.header("📊 Expense Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Spent", f"₹{total:.2f}")

    with col2:
        st.metric("Number of Expenses", len(df))

    # Category-wise totals
    st.subheader("Category-wise Spending")

    category_totals = df.groupby("Category")["Amount"].sum()

    st.bar_chart(category_totals)

    # Delete expenses
    st.divider()
    st.subheader("🗑️ Delete an Expense")

    selected = st.selectbox(
        "Select expense to delete",
        range(len(df)),
        format_func=lambda i: f"{df.iloc[i]['Expense Name']} - ₹{df.iloc[i]['Amount']:.2f}"
    )

    if st.button("Delete Selected Expense"):
        st.session_state.expenses.pop(selected)
        st.rerun()

else:
    st.info("No expenses added yet. Start by adding your first expense!")

# Footer
st.divider()
st.caption("Expense Tracker | Built using Python and Streamlit")
