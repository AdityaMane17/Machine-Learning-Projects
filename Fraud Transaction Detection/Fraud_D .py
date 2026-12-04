import streamlit as st
import pandas as pd
import numpy as np
import joblib

model = joblib.load("fraud_detecttion_pipline.pkl")
st.title("Fraud Detection App")
st.markdown("Please enter the transaction details and use the predict button")
st.divider()

transaction_type = st.selectbox("Transaction Type", ["PAYMENT","TRANSFER" , "CASH_OUT", "DEposit"])
amount = st.number_input("Amount", min_value=0.0, value=1000.0)
old_balance_org = st.number_input("Old Balance (Sender)", min_value=0.0, value=1000.0)
new_balance_org = st.number_input("New Balance (Sender)", min_value=0.0, value=9000.0)
old_balance_dest = st.number_input("Old Balance (Reciever)", min_value=0.0, value=0.0)
new_balance_dest = st.number_input("New Balance (Reciever)", min_value=0.0, value=0.0)
if st.button("Predict"):
  input_data = pd.DataFrame({
      "type": [transaction_type],
      "amount": [amount],
      "oldbalanceOrg": [old_balance_org],
      "newbalanceOrig": [new_balance_org],
      "oldbalanceDest": [old_balance_dest],
      "newbalanceDest": [new_balance_dest]
  })
  prediction = model.predict(input_data)[0]

  st.subheader(f"Prediction : '{int(prediction)}'")

  if prediction == 1:
    st.error("Fraudulent Transaction")
  else:
    st.success("Non-Fraudulent Transaction")
