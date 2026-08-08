import streamlit as st
import pandas as pd
import pickle

# Load the trained model
with open("churn_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page title
st.title("📊 Customer Churn Prediction")

st.write("Enter customer details to predict whether the customer will churn.")

# Customer inputs
age = st.number_input("Age", min_value=18, max_value=100, value=35)

tenure = st.number_input(
    "Tenure (Months)",
    min_value=0,
    max_value=100,
    value=12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    max_value=200.0,
    value=65.0
)

tech_support = st.selectbox(
    "Tech Support",
    ["No", "Yes"]
)

# Convert Tech Support into number
if tech_support == "Yes":
    tech_support_value = 1
else:
    tech_support_value = 0

# Prediction button
if st.button("Predict Churn"):

    # Create input data
    input_data = pd.DataFrame([{
        "Age": age,
        "Tenure": tenure,
        "MonthlyCharges": monthly_charges,
        "TechSupport": tech_support_value
    }])

    # Make prediction
    prediction = model.predict(input_data)

    # Display result
    if prediction[0] == 1:
        st.error("🚨 Customer is likely to CHURN")
    else:
        st.success("✅ Customer is likely to STAY")