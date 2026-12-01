# Customer Churn Prediction

## Technology Stack

- **Python**
- **Pandas** - data loading and preprocessing
- **scikit-learn** - model training and evaluation
- **Joblib** - model serialization
- **Streamlit** - interactive web application
- **Jupyter Notebook** - data analysis and model development

## Project Structure

```text
churn-prediction-using-data-science/
|-- app.py                  # Streamlit application
|-- notebook.ipynb          # Data analysis and model training
|-- churn_data.csv          # Customer churn dataset
|-- churn_model.pkl         # Trained machine-learning model
|-- model_columns.pkl       # Model feature-column schema
|-- README.md               # Project documentation
```

## Getting Started
python -m streamlit run app.py 

streamlit run app.py

Open the local URL printed in your terminal. Enter the customer's tenure, monthly charges, technical support status, and contract type, then select **Predict Customer Churn**.


Customer Churn Prediction
1. Dataset loading and inspection
   Load 7,043 customer records with 21 columns.

2. Feature selection
   Select tenure, MonthlyCharges, TechSupport, and Contract.

3. Data encoding
   Convert the categorical features into numerical columns using pd.get_dummies(). The four selected inputs become six model features.

4. Train-test split
   Use 80% of the data for training and 20% for testing.

5. Model training
   Train Logistic Regression and Decision Tree classifiers.

6. Model evaluation
   Compare accuracy, precision, recall, F1-score, and the confusion matrix.

7. Model saving
   Save the trained model and its expected feature-column names using Joblib.

8. Streamlit application
   Collect new customer details, prepare the inputs, and display the predicted churn status and probability.

## How It Works

1. The trained model and expected feature columns are loaded.
2. The user enters customer details in the Streamlit form.
3. Categorical values are encoded with `pandas.get_dummies`.
4. Input columns are aligned with the model's training schema.
5. The model predicts churn and calculates a probability.
6. The application presents the result and a suggested customer action.

## Dataset

The project uses the Telco Customer Churn dataset from Kaggle. It contains 7,043 customer records and 21 columns covering demographics, subscribed services, account information, billing details, and churn status.

**Dataset source:** [Telco Customer Churn on Kaggle](https://www.kaggle.com/code/amrbakr95/telco-customer-churn-logistic-regression/input)


## Author

**Rohit Rana**

- GitHub: [Rohit-Rana-01](https://github.com/Rohit-Rana-01)
