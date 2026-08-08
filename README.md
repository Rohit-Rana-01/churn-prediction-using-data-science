# 📊 Customer Churn Prediction Using Machine Learning

A simple machine learning project that predicts whether a customer is likely to **churn** or **stay** based on basic customer information.

The project uses a **Decision Tree Classifier** and provides a simple **Streamlit web interface** for making predictions.

## 🎯 Project Objective

The main objective of this project is to build a basic customer churn prediction system using machine learning.

The system takes customer details such as:

* Age
* Tenure 
* Monthly Charges
* Tech Support

and predicts whether the customer is likely to:

* 🚨 **Churn**
* ✅ **Stay**

## 🛠️ Technologies Used

* **Python**
* **Pandas** – Data loading and preprocessing
* **Scikit-learn** – Machine learning
* **Decision Tree Classifier** – Churn prediction
* **Streamlit** – Web interface
* **Pickle** – Saving and loading the trained model
* **Jupyter Notebook** – Model development and testing

## 📁 Project Structure

Customer-Churn-Project/
│
├── customer_churn_data.csv
├── churn_prediction_basic.ipynb
├── churn_model.pkl
├── app.py
└── README.md

 
## 🔄 Project Workflow

Customer Dataset
       ↓
Data Loading using Pandas
       ↓
Data Preprocessing
       ↓
Label Encoding
       ↓
Feature Selection
       ↓
Train-Test Split
       ↓
Decision Tree Classifier
       ↓
Model Training
       ↓
Prediction
       ↓
Accuracy Evaluation
       ↓
Save Model
       ↓
Streamlit Application
       ↓
Churn / Stay Prediction


## 📊 Features Used

For simplicity, the machine learning model uses four features:

1. **Age** – Customer's age
2. **Tenure** – Number of months the customer has been with the company
3. **Monthly Charges** – Customer's monthly payment
4. **Tech Support** – Whether the customer has technical support

The target variable is:

**Churn** – Whether the customer leaves the service.

## 🤖 Machine Learning Model

The project uses a **Decision Tree Classifier** from Scikit-learn.

The dataset is divided into:

* **80% Training Data**
* **20% Testing Data**

The model is trained using the training data and then tested using unseen testing data.

The model's performance is measured using **accuracy**.

## 🌐 Streamlit Application

The Streamlit application provides a simple interface where the user can enter:

* Age
* Tenure
* Monthly Charges
* Tech Support

After clicking the **Predict Churn** button, the trained model predicts whether the customer is likely to churn or stay.

## 📌 Expected Output

The application displays one of two results:


🚨 Customer is likely to CHURN


or


✅ Customer is likely to STAY


## 🔮 Future Scope

The project can be improved in the future by:

* Using more customer features
* Trying different machine learning algorithms
* Improving model accuracy
* Adding data visualizations
* Adding more evaluation metrics
* Deploying the application online
* Using a larger real-world customer dataset

## 👨‍💻 Author
Rohit Rana

