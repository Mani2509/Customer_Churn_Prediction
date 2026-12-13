
# Customer Churn Prediction System

## Project Description
Customer Churn Prediction System is a Machine Learning based application used to predict whether a customer is likely to leave a company's service.

The system uses customer information to predict churn probability and classify customers into different risk levels.

## Project Objectives
- Predict customer churn.
- Calculate churn probability.
- Identify customer risk levels.
- Perform single customer prediction.
- Perform batch customer prediction using CSV files.
- Provide customer churn analysis through a dashboard.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- FastAPI
- Joblib
- REST API

## Machine Learning
- Logistic Regression
- RandomizedSearchCV
- Feature Engineering
- Data Preprocessing
- Model Evaluation
- Classification Metrics

## Features
- Single Customer Prediction
- Batch Customer Prediction
- CSV File Upload
- CSV Data Validation
- Churn Probability Calculation
- Risk Level Classification
- Customer Churn Dashboard
- Probability Analysis
- Risk Level Filtering
- Churn Status Filtering
- CSV Result Download

## Risk Classification
- Low Risk: Probability below 30%
- Medium Risk: Probability from 30% to below 50%
- High Risk: Probability 50% and above

## Project Structure
Customer_Churn_Prediction/
- main_fastapi.py
- streamlit_app.py
- churn_pipeline.pkl
- prediction.log
- requirements.txt
- README.md
- .gitignore

## Installation

Install the required packages:

pip install -r requirements.txt

## Run the Application

### Start FastAPI Backend

python main_fastapi.py

### Start Streamlit Frontend

streamlit run streamlit_app.py

## API Documentation

http://127.0.0.1:8000/docs

## Application
The application provides customer churn predictions, probability analysis, risk classification, and batch prediction results through a Streamlit interface.
