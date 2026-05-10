import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="Gold Price Predictor", page_icon="💰")

st.title("💰 Gold Price Prediction")
st.write("Enter financial values to predict gold price (GLD)")

# Inputs
SPX = st.number_input("S&P 500 Index (SPX)", value=1400.0)
USO = st.number_input("Oil Price (USO)", value=75.0)
SLV = st.number_input("Silver Price (SLV)", value=15.0)
EUR_USD = st.number_input("EUR/USD", value=1.47)

# Predict
if st.button("Predict Gold Price"):
    input_data = np.array([[SPX, USO, SLV, EUR_USD]])
    prediction = model.predict(input_data)

    st.success(f"Predicted Gold Price (GLD): {prediction[0]:.2f}")