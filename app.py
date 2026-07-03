import streamlit as st
import pandas as pd
import pickle

# 1. Page Configuration & Header
st.set_page_config(page_title="Churn Predictor", page_icon="📊", layout="centered")

st.title("📊 Customer Churn Intelligence Dashboard")
st.markdown("Use this interactive interface to check a customer's likelihood of churning.")
st.write("---")

# 2. Safely Load the Model
@st.cache_resource
def load_saved_model():
    try:
        with open("churn_model.pkl", "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return None

model = load_saved_model()

if model is None:
    st.error("❌ **Error:** `churn_model.pkl` not found! Please run the save cell in your Jupyter Notebook first.")
    st.stop()

# 3. Create Two Columns for Inputs
col1, col2 = st.columns(2)

with col1:
    st.subheader("👤 Profile")
    customer_id = st.number_input("Customer ID", min_value=1, value=1001, step=1)
    age = st.slider("Age", min_value=18, max_value=100, value=35)
    gender = st.selectbox("Gender", options=["Female", "Male"])
    tenure = st.slider("Tenure (Months)", min_value=0, max_value=72, value=12)

with col2:
    st.subheader("💼 Subscription & Billing")
    contract_type = st.selectbox("Contract Type", options=["Month-to-Month", "One-Year", "Two-Year"])
    internet_service = st.selectbox("Internet Service", options=["DSL", "Fiber Optic", "None"])
    tech_support = st.selectbox("Tech Support Included?", options=["No", "Yes"])
    monthly_charges = st.number_input("Monthly Charges ($)", min_value=10.0, max_value=200.0, value=65.0)

# Auto-calculate an estimated total charge to make it easier for the user
estimated_total = float(tenure * monthly_charges)
total_charges = st.number_input("Total Charges ($)", min_value=0.0, value=estimated_total)

# 4. Map the String Choices to Numbers (Matches LabelEncoder from Notebook)
gender_map = {"Female": 0, "Male": 1}
contract_map = {"Month-to-Month": 0, "One-Year": 1, "Two-Year": 2}
internet_map = {"DSL": 0, "Fiber Optic": 1, "None": 2}
support_map = {"No": 0, "Yes": 1}

# Assemble feature row in the correct X_train sequence
input_data = pd.DataFrame([{
    "CustomerID": customer_id,
    "Age": age,
    "Gender": gender_map[gender],
    "Tenure": tenure,
    "MonthlyCharges": monthly_charges,
    "ContractType": contract_map[contract_type],
    "InternetService": internet_map[internet_service],
    "TotalCharges": total_charges,
    "TechSupport": support_map[tech_support]
}])

st.write("---")

# 5. Prediction Engine Button
if st.button("🔮 Run Churn Analysis", type="primary", use_container_width=True):
    # Predict using the loaded decision tree model
    prediction = model.predict(input_data)
    
    st.subheader("Analysis Result")
    if prediction[0] == 1:
        st.error("🚨 **High Risk Alert:** This customer is predicted to **CHURN**.")
        st.metric(label="Retention Action Required", value="High Risk", delta="- Churn Danger")
    else:
        st.success("✅ **Good News:** This customer is predicted to **STAY**.")
        st.metric(label="Retention Status", value="Safe", delta="Healthy Account", delta_color="normal")