import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load(r"E:\AI-Finance-Fraud-Detection\fraud_model.pkl")

# Website title
st.title("AI Financial Fraud Detection System")

st.write("Enter transaction details below")

# User Inputs
amount = st.number_input("Transaction Amount")

time = st.number_input("Transaction Time")

location = st.selectbox(
    "Location",
    [1, 2, 3]
)

device = st.selectbox(
    "Device",
    [0, 1, 2]
)

risk_score = st.slider(
    "Risk Score",
    0,
    100
)

# Predict Button
if st.button("Check Transaction"):

    new_transaction = pd.DataFrame(
        [[amount, time, location, device, risk_score]],
        columns=[
            "amount",
            "time",
            "location",
            "device",
            "risk_score"
        ]
    )

    prediction = model.predict(new_transaction)

    if prediction[0] == 1:
        st.error("FRAUD DETECTED")
    else:
        st.success("SAFE TRANSACTION")