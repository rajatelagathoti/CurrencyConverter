import streamlit as st

st.set_page_config(page_title="Currency Converter", page_icon="💱", layout="centered")

st.title("Currency Converter 💱")
st.markdown('<style>button[data-testid="stBaseButton-primary"]{background-color:#FF6B00!important;border-color:#FF6B00!important}</style>', unsafe_allow_html=True)

# 1. Exchange Rate Input
c_value = st.number_input(
    "Exchange rate (Value of 1 unit of your currency):",
    min_value=0.0,
    value=22.90,
    format="%.4f",
    help="Example: If 1 AED = 22.90 INR, enter 22.90 here.",
)

# 2. Amount Input
notes = st.number_input(
    "Amount to convert:",
    min_value=0.0,
    value=100.0,
    format="%.2f",
    help="Enter how much money you want to convert.",
)

# 3. Output
if st.button("Convert", type="primary", use_container_width=True):
    gen_c = notes * c_value
    st.success(f"Converted Amount: **{gen_c:,.2f}** (from {notes:,.2f})")
    
