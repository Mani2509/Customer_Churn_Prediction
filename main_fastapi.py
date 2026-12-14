from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
import joblib
import pandas as pd
import numpy as np
import logging
from datetime import datetime
import time


# Logging Configuration
logging.basicConfig(
    filename="prediction.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

#Load Model file
model = joblib.load("customer_churn_prediction.pkl")

# Create FastAPI Application
app = FastAPI(
    title="Customer Churn Prediction API",
    description="API for predicting customer churn",
    version="1.0.0"
)

# Define Customer Input

class CustomerData(BaseModel):

    gender: Literal["Male", "Female"]
    SeniorCitizen: Literal[0, 1]
    Partner: Literal["Yes", "No"]
    Dependents: Literal["Yes", "No"]
    tenure: int = Field(ge=0, le=72)
    PhoneService: Literal["Yes", "No"]
    MultipleLines: Literal["Yes", "No", "No phone service"]
    InternetService: Literal["DSL", "Fiber optic", "No"]
    OnlineSecurity: Literal["Yes", "No", "No internet service"]
    OnlineBackup: Literal["Yes", "No", "No internet service"]
    DeviceProtection: Literal["Yes", "No", "No internet service"]
    TechSupport: Literal["Yes", "No", "No internet service"]
    StreamingTV: Literal["Yes", "No", "No internet service"]
    StreamingMovies: Literal["Yes", "No", "No internet service"]
    Contract: Literal["Month-to-month", "One year", "Two year"]
    PaperlessBilling: Literal["Yes", "No"]
    PaymentMethod: Literal["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]
    MonthlyCharges: float = Field(ge=0)
    TotalCharges: float = Field(ge=0)


def create_features(df):

    service_columns = ['PhoneService', 'MultipleLines', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies']

    df['NumberOfServices'] = (df[service_columns] == 'Yes').sum(axis=1)
    df['NumberOfServices'] = df['NumberOfServices'] + (df['InternetService'] != 'No').astype(int)

    df["AverageMonthlySpend"] = df["TotalCharges"] / df["tenure"].replace(0, np.nan)
    df["AverageMonthlySpend"] = df["AverageMonthlySpend"].fillna(df["MonthlyCharges"]).replace( [np.inf, -np.inf], np.nan)
    df["AverageMonthlySpend"] = df["AverageMonthlySpend"].fillna(df["MonthlyCharges"])

    df["TenureGroup"] = pd.cut(
        df["tenure"],
        bins=[-1, 12, 24, 48, 72],
        labels=["0-12", "13-24", "25-48", "49-72"])

    return df



# Health Endpoint
@app.get("/health")
def health_check():
    return {"status": "Healthy",
            "message": "Customer Churn Prediction API is running"}



#Prediction Endpoint
@app.post("/predict")
def predict_churn(customer: CustomerData):
    start_time = time.perf_counter()

    input_data = pd.DataFrame([customer.model_dump()])
    input_data = create_features(input_data)
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]
    if probability < 0.30:
        risk = "Low Risk"

    elif probability < 0.50:
        risk = "Medium Risk"

    else:
        risk = "High Risk"

    response_time = (time.perf_counter() - start_time) * 1000

    result = {
            "Churn Prediction": "Yes" if prediction == 1 else "No",
            "Churn Probability": round(float(probability) * 100, 2),
            "Risk Level": risk
        }

    logging.info({
        "timestamp": datetime.now().isoformat(),
        "customer_input": customer.model_dump(),
        "churn_probability": result["Churn Probability"],
        "risk_level": risk,
        "response_time_ms": round(response_time, 2)
    })

    return result


    




# Batch Prediction Endpoint
@app.post("/predict/batch")
def predict_batch(customers: list[CustomerData]):
    start_time = time.perf_counter()

    input_data = pd.DataFrame([customer.model_dump() for customer in customers])
    input_data = create_features(input_data)
    predictions = model.predict(input_data)
    probabilities = model.predict_proba(input_data)[:, 1]
    results = []

    for customer, prediction, probability in zip(customers,predictions, probabilities):
        if probability < 0.30:
            risk = "Low Risk"

        elif probability < 0.50:
            risk = "Medium Risk"

        else:
            risk = "High Risk"

        results.append({
            "Churn Prediction": "Yes" if prediction == 1 else "No",
            "Churn Probability": round(float(probability) * 100, 2),
            "Risk Level": risk
        })

        logging.info({
            "timestamp": datetime.now().isoformat(),
            "customer_input": customer.model_dump(),
            "churn_probability": round(float(probability) * 100, 2),
            "risk_level": risk
        })

    response_time = (time.perf_counter() - start_time) * 1000
    logging.info({
        "timestamp": datetime.now().isoformat(),
        "total_customers": len(customers),
        "response_time_ms": round(response_time, 2)
        })
    
    return {"results": results}







# Run API
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main_fastapi:app", host="127.0.0.1", port=8000, reload=True)
