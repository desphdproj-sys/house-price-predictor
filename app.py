import streamlit as st
import numpy as np
from joblib import load

# Load trained model
model = load('linear_regression_model.joblib')

st.title("🏠 House Price Predictor")

# User input
house_size = st.number_input("Enter house size (sqft):", min_value=500, max_value=2000, value=750)

# Prediction
if st.button("Predict"):
    input_array = np.array([[house_size]])
    predicted_price = model.predict(input_array)[0]
    st.success(f"Predicted Price: RM {predicted_price:,.2f}")