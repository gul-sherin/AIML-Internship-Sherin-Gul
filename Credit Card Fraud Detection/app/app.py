import streamlit as st
import pandas as pd
import joblib
import os


# Page configuration
st.set_page_config(
    page_title="Credit Card Fraud Detector",
    page_icon="💳",
    layout="centered"
)


# Load trained model
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "fraud_detection_model.pkl"
)

model = joblib.load(MODEL_PATH)


# Application title
st.title("💳 Credit Card Fraud Detector")

st.write(
    "Enter the transaction details below to determine whether "
    "the transaction is likely to be fraudulent."
)


# Transaction details
st.subheader("Transaction Details")

amount = st.number_input(
    "Transaction Amount",
    min_value=0.0,
    value=100.0
)

transaction_hour = st.slider(
    "Transaction Hour",
    min_value=0,
    max_value=23,
    value=12
)

merchant_category = st.selectbox(
    "Merchant Category",
    [
        'Electronics', 'Travel', 'Grocery', 'Food', 'Clothing'
    ]
)

foreign_transaction = st.selectbox(
    "Foreign Transaction",
    ["No", "Yes"]
)

location_mismatch = st.selectbox(
    "Location Mismatch",
    ["No", "Yes"]
)

device_trust_score = st.slider(
    "Device Trust Score",
    min_value=0,
    max_value=100,
    value=75
)

velocity_last_24h = st.number_input(
    "Transactions in Last 24 Hours",
    min_value=0,
    value=3
)

cardholder_age = st.number_input(
    "Cardholder Age",
    min_value=18,
    max_value=100,
    value=35
)


# Convert user selections to model format
foreign_transaction_value = 1 if foreign_transaction == "Yes" else 0
location_mismatch_value = 1 if location_mismatch == "Yes" else 0


# Prediction
if st.button("Predict Transaction"):

    input_data = pd.DataFrame({
        "amount": [amount],
        "transaction_hour": [transaction_hour],
        "merchant_category": [merchant_category],
        "foreign_transaction": [foreign_transaction_value],
        "location_mismatch": [location_mismatch_value],
        "device_trust_score": [device_trust_score],
        "velocity_last_24h": [velocity_last_24h],
        "cardholder_age": [cardholder_age]
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.divider()

    if prediction == 1:
        st.error("⚠️ Fraudulent Transaction")
        st.write(f"Fraud Probability: **{probability:.2%}**")
    else:
        st.success("✅ Legitimate Transaction")
        st.write(f"Fraud Probability: **{probability:.2%}**")