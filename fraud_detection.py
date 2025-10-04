import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("fraud_detection_model.pkl")

# Title and instructions
st.title("Credit Card Fraud Detection")
st.markdown("Please enter the transaction details and click the Predict button.")
st.divider()

# User inputs
transaction_type = st.selectbox(
    "Transaction Type",
    ["PAYMENT", "TRANSFER", "CASH_OUT", "DEPOSIT"]
)

amount = st.number_input("Amount", min_value=0.0, value=1000.0)
oldbalanceOrg = st.number_input("Old Balance(Sender)", min_value=0.0, value=10000.0)
newbalanceOrig = st.number_input("New Balance(Sender)", min_value=0.0, value=9000.0)
oldbalanceDest = st.number_input("Old Balance(Receiver)", min_value=0.0, value=0.0)
newbalanceDest = st.number_input("New Balance(Receiver)", min_value=0.0, value=0.0)

# Prediction button
if st.button("Predict"):
    # Create input DataFrame for the model
    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    # Make prediction
    prediction = model.predict(input_data)[0]

    st.subheader(f"Prediction: {int(prediction)}")

    if prediction == 1:
        st.error("The transaction is Fraudulent")
    else:
        st.success("The transaction looks like not Fraudulent")

