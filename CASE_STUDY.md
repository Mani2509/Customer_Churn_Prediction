
# Customer Churn Prediction System
## One-Page Case Study

### 1. Business Problem
Customer churn is a major challenge for subscription-based businesses. Losing existing customers affects revenue and business growth. Identifying customers who are likely to leave helps businesses take preventive actions.

### 2. Project Objective
To develop a Machine Learning system that predicts customer churn probability and classifies customers into Low, Medium, and High risk categories.

### 3. Dataset
- Dataset: Telco Customer Churn
- Total Records: 7,043
- Target Variable: Churn

### 4. Data Processing
- Data cleaning and validation
- Exploratory Data Analysis (EDA)
- Feature engineering
- Categorical encoding
- Numerical preprocessing

### 5. Machine Learning
Models evaluated:
- Logistic Regression
- Random Forest
- XGBoost

Hyperparameter tuning and 5-fold Stratified Cross-Validation were used during model development.

### 6. Model Performance
Selected Model: Logistic Regression

| Metric | Score |
|---|---:|
| Accuracy | 74.05% |
| Precision | 50.66% |
| Recall | 81.79% |
| F1-Score | 62.57% |
| ROC-AUC | 84.32% |
| PR-AUC | 63.15% |

### 7. Application Features
- Single customer churn prediction
- Batch prediction using CSV upload
- Churn probability calculation
- Low, Medium, and High risk classification
- Prediction logging
- FastAPI REST API
- Streamlit user interface

### 8. Deployment
- Frontend: Streamlit
- Backend: FastAPI
- Model: Scikit-learn Pipeline
- Version Control: GitHub

### 9. Business Impact
The system helps businesses identify customers at risk of leaving, prioritize retention efforts, and make data-driven decisions.

### 10. Project Links
- GitHub: https://github.com/Mani2509/Customer_Churn_Prediction
- Streamlit: https://customerchurnprediction-dfwhfjt2aqygs22iblsarc.streamlit.app/
- FastAPI: https://customer-churn-prediction-aocv.onrender.com/docs
