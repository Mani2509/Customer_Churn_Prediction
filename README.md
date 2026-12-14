# Customer Churn Prediction System

## Project Description

Customer Churn Prediction System is a Machine Learning based application used to predict whether a customer is likely to leave a company's service.

The system uses customer information to predict churn probability and classify customers into different risk levels.

It provides both single customer prediction and batch customer prediction through an interactive Streamlit application connected to a FastAPI backend.

## Live Application

- **Streamlit Application:** https://customerchurnprediction-dfwhfjt2aqygs22iblsarc.streamlit.app/
- **FastAPI Backend:** https://customer-churn-prediction-aocv.onrender.com
- **FastAPI Swagger Documentation:** https://customer-churn-prediction-aocv.onrender.com/docs
- **GitHub Repository:** https://github.com/Mani2509/Customer_Churn_Prediction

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
- Pipeline Development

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
- FastAPI REST API Integration
- Prediction Logging

## Risk Classification

| Risk Level | Churn Probability |
|---|---|
| Low Risk | Below 30% |
| Medium Risk | 30% to below 50% |
| High Risk | 50% and above |

## Machine Learning Workflow

1. Data Collection
2. Data Inspection
3. Data Cleaning
4. Data Preprocessing
5. Exploratory Data Analysis
6. Feature Engineering
7. Train-Test Split
8. Model Training
9. Hyperparameter Tuning using RandomizedSearchCV
10. Model Evaluation
11. Best Model Selection
12. Pipeline Creation and Saving
13. FastAPI Backend Development
14. Streamlit Frontend Development
15. Application Deployment

## Project Architecture

```text
             Customer
                |
                v
       Streamlit Application
                |
                v
          FastAPI Backend
                |
                v
        Feature Engineering
                |
                v
       Saved ML Pipeline
        (Logistic Regression)
                |
                v
        Churn Prediction
                |
                v
       Churn Probability
                |
                v
          Risk Level
                |
                v
       Streamlit Results
```

## Project Structure

```text
Customer_Churn_Prediction/
│
├── main_fastapi.py
├── streamlit_app.py
├── churn_pipeline.pkl
├── prediction.log
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Mani2509/Customer_Churn_Prediction.git
```

### 2. Navigate to Project Folder

```bash
cd Customer_Churn_Prediction
```

### 3. Create Virtual Environment

```bash
python -m venv churn_env
```

### 4. Activate Virtual Environment

Windows:

```bash
churn_env\Scripts\activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

## Run the Application

### Start FastAPI Backend

```bash
python main_fastapi.py
```

Local API Documentation:

http://127.0.0.1:8000/docs

### Start Streamlit Frontend

Open another terminal and run:

```bash
streamlit run streamlit_app.py
```

Local Streamlit Application:

http://localhost:8501

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | API Health Check |
| POST | `/predict` | Single Customer Prediction |
| POST | `/predict/batch` | Batch Customer Prediction |

## Application

The application provides customer churn predictions, probability analysis, risk classification, and batch prediction results through a Streamlit interface.

## Model Deployment

- **Frontend:** Streamlit Cloud
- **Backend:** FastAPI deployed on Render
- **Model:** Scikit-learn Logistic Regression Pipeline
- **Model Serialization:** Joblib

## Future Enhancements

- Advanced Machine Learning Models
- Model Performance Monitoring
- Customer Retention Recommendations
- Automated Model Retraining
- Advanced Customer Analytics

## Author

**Manikandan**

GitHub: https://github.com/Mani2509

---

If you find this project useful, feel free to explore the repository and try the live application.
