import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="GST Calculator",
    page_icon="🧾",
    layout="centered"
)

st.title("🧾 GST Calculator")
st.write("Calculate GST Amount and Total Price")

# User Input
amount = st.number_input(
    "Enter Amount (₹)",
    min_value=0.0,
    value=1000.0,
    step=100.0
)

gst_rate = st.selectbox(
    "Select GST Rate",
    [5, 12, 18, 28]
)

calculation_type = st.radio(
    "Calculation Type",
    ["GST Exclusive", "GST Inclusive"]
)

# Calculate
if st.button("Calculate GST"):

    if calculation_type == "GST Exclusive":

        gst_amount = amount * gst_rate / 100
        total_amount = amount + gst_amount

        st.success("GST Calculation Completed")

        st.metric("Original Amount", f"₹ {amount:,.2f}")
        st.metric("GST Amount", f"₹ {gst_amount:,.2f}")
        st.metric("Total Amount", f"₹ {total_amount:,.2f}")

    else:

        original_amount = amount / (1 + gst_rate / 100)
        gst_amount = amount - original_amount

        st.success("GST Calculation Completed")

        st.metric("Amount Before GST", f"₹ {original_amount:,.2f}")
        st.metric("GST Amount", f"₹ {gst_amount:,.2f}")
        st.metric("Total Amount", f"₹ {amount:,.2f}")

    st.info("GST Rates Available: 5%, 12%, 18%, 28%")
