
import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="Customer Churn Prediction",
    layout="wide"
)

# Application Title
st.title("Customer Churn Prediction System")
st.write("Predict whether a customer is likely to leave the company.")

st.divider()

# Customer Input Form
st.subheader("Customer Information")

with st.form("customer_form"):

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        senior = st.selectbox("Senior Citizen", [0, 1])
        partner = st.selectbox("Partner", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["Yes", "No"])
        tenure = st.number_input("Tenure (Months)", min_value=0, max_value=72, value=12)
        phone = st.selectbox("Phone Service", ["Yes", "No"])
        multiple = st.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])
        internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
        security = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
        backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])

    with col2:
        device = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
        support = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
        tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
        movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])
        contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
        paperless = st.selectbox("Paperless Billing", ["Yes", "No"])
        payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
        monthly = st.number_input("Monthly Charges", min_value=0.0, value=70.5)
        total = st.number_input("Total Charges", min_value=0.0, value=846.0)

    submitted = st.form_submit_button("Predict Churn")

    if submitted:

        customer_data = {
            "gender": gender,
            "SeniorCitizen": senior,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone,
            "MultipleLines": multiple,
            "InternetService": internet,
            "OnlineSecurity": security,
            "OnlineBackup": backup,
            "DeviceProtection": device,
            "TechSupport": support,
            "StreamingTV": tv,
            "StreamingMovies": movies,
            "Contract": contract,
            "PaperlessBilling": paperless,
            "PaymentMethod": payment,
            "MonthlyCharges": monthly,
            "TotalCharges": total
        }

        try:
            response = requests.post(
                "https://customer-churn-prediction-aocv.onrender.com/predict",
                json=customer_data,
                timeout=30
            )

            if response.status_code == 200:

                result = response.json()

                st.divider()
                st.subheader("Prediction Result")

                st.metric(
                    "**Churn Probability**",
                    f"{result['Churn Probability']}%"
                )

                st.write("**Churn Prediction:**", result["Churn Prediction"])
                st.write("**Risk Level:**", result["Risk Level"])

            else:
                st.error(f"API Error: {response.status_code}")
                st.json(response.json())

        except requests.exceptions.RequestException as error:
            st.error(f"Unable to connect to FastAPI: {error}")






# Batch Customer Prediction

import pandas as pd

st.divider()

st.header("Batch Customer Prediction")

st.write("Upload a CSV file to predict multiple customers.")

uploaded_file = st.file_uploader(
    "Choose CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    data.columns = data.columns.str.strip()

    required_columns = ["gender", "SeniorCitizen", "Partner", "Dependents",
        "tenure", "PhoneService", "MultipleLines", "InternetService",
        "OnlineSecurity", "OnlineBackup", "DeviceProtection",
        "TechSupport", "StreamingTV", "StreamingMovies",
        "Contract", "PaperlessBilling", "PaymentMethod",
        "MonthlyCharges", "TotalCharges"
    ]

    st.subheader("Uploaded Customer Data")

    missing_columns = []
    for column in required_columns:
        if column not in data.columns:
            missing_columns.append(column)

    if missing_columns:
        st.error("Required Columns Missing")
        for column in missing_columns:
            st.write("Missing:", column)

    else:
        data = data[required_columns].copy()
        st.dataframe(data)

        if st.button("Predict Batch Churn"):

            errors = []

            allowed_values = {
                "gender": ["Male", "Female"],
                "Partner": ["Yes", "No"],
                "Dependents": ["Yes", "No"],
                "PhoneService": ["Yes", "No"],
                "MultipleLines": ["Yes", "No", "No phone service"],
                "InternetService": ["DSL", "Fiber optic", "No"],
                "OnlineSecurity": ["Yes", "No", "No internet service"],
                "OnlineBackup": ["Yes", "No", "No internet service"],
                "DeviceProtection": ["Yes", "No", "No internet service"],
                "TechSupport": ["Yes", "No", "No internet service"],
                "StreamingTV": ["Yes", "No", "No internet service"],
                "StreamingMovies": ["Yes", "No", "No internet service"],
                "Contract": ["Month-to-month", "One year", "Two year"],
                "PaperlessBilling": ["Yes", "No"],
                "PaymentMethod": ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]
            }

            numeric_columns = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]

            

            for column in numeric_columns:
                data[column] = pd.to_numeric(data[column], errors="coerce")

                if data[column].notna().any():
                    data[column] = data[column].fillna(data[column].median())

            for column in allowed_values:
                data[column] = data[column].astype("string").str.strip()

                data[column] = data[column].replace("", pd.NA)

                if data[column].notna().any():
                    data[column] = data[column].fillna(data[column].mode()[0])

                invalid = ~data[column].isin(allowed_values[column])

                if invalid.any():
                    errors.append(f"{column}: Invalid values in rows {list(data.index[invalid] + 2)}")

            for column in numeric_columns:
                if data[column].isna().any():
                    errors.append(f"{column}: Cannot fill missing numeric values")

            if data["SeniorCitizen"].notna().all():
                invalid = ~data["SeniorCitizen"].isin([0, 1])

                if invalid.any():
                    errors.append(f"SeniorCitizen: Only 0 or 1 allowed. Invalid rows: {list(data.index[invalid] + 2)}")

            if data["tenure"].notna().all():
                invalid = ~data["tenure"].between(0, 72)

                if invalid.any():
                    errors.append(f"tenure: Value must be between 0 and 72. Invalid rows: {list(data.index[invalid] + 2)}")

            for column in ["MonthlyCharges", "TotalCharges"]:
                if data[column].notna().all():
                    invalid = data[column] < 0

                    if invalid.any():
                        errors.append(f"{column}: Negative values not allowed. Invalid rows: {list(data.index[invalid] + 2)}")

            if errors:
                st.error("CSV Validation Failed")

                for error in errors:
                    st.write(error)

            else:
                st.success("All 19 Columns Validation Successful!")

                data["SeniorCitizen"] = data["SeniorCitizen"].astype(int)
                data["tenure"] = data["tenure"].astype(int)

                customer_list = data.to_dict(orient="records")

                try:
                    response = requests.post(
                        "https://customer-churn-prediction-aocv.onrender.com/predict/batch",
                        json=customer_list,
                        timeout=60
                    )

                    if response.status_code == 200:
                        result = response.json()
                        result_data = pd.DataFrame(result["results"])

                        final_data = pd.concat(
                            [data.reset_index(drop=True), result_data],
                            axis=1
                        )

                        st.subheader("Batch Prediction Results")
                        st.dataframe(final_data)

                        csv_file = final_data.to_csv(index=False)

                        st.download_button(
                            "Download Results",
                            csv_file,
                            "churn_predictions.csv",
                            "text/csv"
                        )

                        st.divider()

                        st.header("Customer Churn Dashboard")

                        total_customers = len(final_data)

                        churn_customers = (final_data["Churn Prediction"] == "Yes").sum()

                        non_churn_customers = (final_data["Churn Prediction"] == "No").sum()

                        high_risk = (final_data["Risk Level"] == "High Risk").sum()

                        medium_risk = (final_data["Risk Level"] == "Medium Risk").sum()

                        low_risk = (final_data["Risk Level"] == "Low Risk").sum()

                        col1, col2, col3 = st.columns(3)

                        col1.metric("Total Customers", total_customers)

                        col2.metric("Churn Customers", churn_customers)

                        col3.metric("Non-Churn Customers", non_churn_customers)

                        st.subheader("Churn Prediction Summary")

                        churn_summary = pd.DataFrame({
                            "Customer Type": ["Churn", "Non-Churn"],
                            "Count": [churn_customers, non_churn_customers]
                        })

                        st.bar_chart(churn_summary, x="Customer Type", y="Count")
                        st.subheader("Risk Level Summary")

                        risk_summary = pd.DataFrame({
                            "Risk Level": ["High Risk", "Medium Risk", "Low Risk"],
                            "Count": [high_risk, medium_risk, low_risk]
                        })

                        st.bar_chart(risk_summary, x="Risk Level", y="Count")

                        col1, col2, col3 = st.columns(3)
                        col1.metric("High Risk", high_risk)
                        col2.metric("Medium Risk", medium_risk)
                        col3.metric("Low Risk", low_risk)

                        st.divider()

                        st.divider()

                        st.header("Churn Probability Analysis")

                        average_probability = final_data["Churn Probability"].mean()

                        highest_probability = final_data["Churn Probability"].max()

                        lowest_probability = final_data["Churn Probability"].min()

                        col1, col2, col3 = st.columns(3)

                        col1.metric("Average Probability", f"{average_probability:.2f}%")

                        col2.metric("Highest Probability", f"{highest_probability:.2f}%")

                        col3.metric("Lowest Probability", f"{lowest_probability:.2f}%")

                        
                        st.subheader("Churn Probability Distribution")

                        probability_data = pd.DataFrame({
                            "Probability Range": [
                                "0-10%", "10-20%", "20-30%", "30-40%", "40-50%",
                                "50-60%", "60-70%", "70-80%", "80-90%", "90-100%"
                            ],
                            "Customer Count": [
                                ((final_data["Churn Probability"] >= 0) & (final_data["Churn Probability"] < 10)).sum(),
                                ((final_data["Churn Probability"] >= 10) & (final_data["Churn Probability"] < 20)).sum(),
                                ((final_data["Churn Probability"] >= 20) & (final_data["Churn Probability"] < 30)).sum(),
                                ((final_data["Churn Probability"] >= 30) & (final_data["Churn Probability"] < 40)).sum(),
                                ((final_data["Churn Probability"] >= 40) & (final_data["Churn Probability"] < 50)).sum(),
                                ((final_data["Churn Probability"] >= 50) & (final_data["Churn Probability"] < 60)).sum(),
                                ((final_data["Churn Probability"] >= 60) & (final_data["Churn Probability"] < 70)).sum(),
                                ((final_data["Churn Probability"] >= 70) & (final_data["Churn Probability"] < 80)).sum(),
                                ((final_data["Churn Probability"] >= 80) & (final_data["Churn Probability"] < 90)).sum(),
                                ((final_data["Churn Probability"] >= 90) & (final_data["Churn Probability"] <= 100)).sum()
                            ]
                        })

                        st.bar_chart(
                            probability_data,
                            x="Probability Range",
                            y="Customer Count"
                        )


                    else:
                        st.error("Batch Prediction Failed")
                        st.json(response.json())

                except requests.exceptions.RequestException as error:
                    st.error(f"FastAPI Connection Error: {error}")
