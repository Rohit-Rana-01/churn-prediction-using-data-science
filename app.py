
import streamlit as st
import pandas as pd
import joblib

# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Customer Churn Predictor")

st.write(
    "Enter customer details to predict "
    "whether the customer is likely to leave."
)

st.divider()


# ----------------------------------
# 2. LOAD TRAINED MODEL
# ----------------------------------

@st.cache_resource
def load_model():

    model = joblib.load("churn_model.pkl")

    model_columns = joblib.load("model_columns.pkl")

    return model, model_columns


try:
    model, model_columns = load_model()

except FileNotFoundError:
    st.error(
        "Model files not found! "
        "Please keep churn_model.pkl and "
        "model_columns.pkl in the project folder."
    )
    st.stop()


st.success("Machine Learning model loaded successfully!")


# ----------------------------------
# 3. CUSTOMER INPUT FORM
# ----------------------------------

st.subheader("Enter Customer Details")

with st.form("customer_form"):

    tenure = st.number_input(
        "Tenure (Months)",
        min_value=0,
        max_value=72,
        value=12
    )

    monthly_charges = st.number_input(
        "Monthly Charges ($)",
        min_value=0.0,
        value=75.0
    )

    tech_support = st.selectbox(
        "Tech Support",
        ["No", "Yes", "No internet service"]
    )

    contract = st.selectbox(
        "Contract Type",
        ["Month-to-month", "One year", "Two year"]
    )

    predict_button = st.form_submit_button(
        "🔍 Predict Customer Churn",
        use_container_width=True
    )


# ----------------------------------
# 4. MAKE PREDICTION
# ----------------------------------

if predict_button:

    # Create customer data
    new_customer = pd.DataFrame([{
        "tenure": tenure,
        "MonthlyCharges": monthly_charges,
        "TechSupport": tech_support,
        "Contract": contract
    }])

    # Convert categorical data into numerical columns
    new_customer = pd.get_dummies(
        new_customer,
        drop_first=True,
        dtype=int
    )

    # Match the exact columns used during model training
    new_customer = new_customer.reindex(
        columns=model_columns,
        fill_value=0
    )

    # Predict customer churn
    prediction = model.predict(new_customer)[0]

    # Get churn probability
    probability = model.predict_proba(new_customer)[0][1]

    st.divider()

    st.subheader("Prediction Result")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

    with col2:
        result = (
            "Likely to Churn"
            if prediction == 1
            else "Likely to Stay"
        )

        st.metric(
            "Customer Status",
            result
        )

    st.progress(float(probability))

    if prediction == 1:

        st.error(
            "⚠️ This customer is predicted to churn. "
            "Consider taking retention measures."
        )

    else:

        st.success(
            "✅ This customer is predicted to stay."
        )


# ----------------------------------
# 5. FOOTER
# ----------------------------------

st.divider()

st.caption(
    "Customer Churn Prediction System | "
    "Built using Python, Streamlit and Machine Learning"
)
