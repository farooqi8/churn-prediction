import joblib
import pandas as pd
import numpy as np

model = joblib.load("models/best_model.pkl")
scaler = joblib.load("models/scaler.pkl")
feature_names = joblib.load("models/feature_names.pkl")

def predict_churn(customer_data):
    df = pd.DataFrame([customer_data])

    df["Avg_Monthly_Spend"] = round(df["Total_Charges"] / df["Tenure_Months"], 2)

    service_columns = ["Online_Security", "Online_Backup", "Device_Protection", "Tech_Support", "Streaming_TV", "Streaming_Movies"]
    df["Total_Services"] = df[service_columns].apply(lambda x: (x == "Yes").sum(), axis=1)

    df["Has_Internet"] = df["Internet_Service"].apply(lambda x: 1 if x != "No" else 0)

    binary_yes_no = ["Senior_Citizen", "Partner", "Dependents", "Phone_Service", "Paperless_Billing"]
    for col in binary_yes_no:
        df[col] = df[col].map({"Yes": 1, "No": 0})

    df["Gender"] = df["Gender"].map({"Male": 1, "Female": 0})

    df = pd.get_dummies(df, columns=[
        "Multiple_Lines", "Internet_Service", "Online_Security",
        "Online_Backup", "Device_Protection", "Tech_Support",
        "Streaming_TV", "Streaming_Movies", "Contract",
        "Payment_Method"
    ], drop_first=True)

    tenure_val = df["Tenure_Months"].values[0]
    if tenure_val <= 12:
        tenure_group = "New"
    elif tenure_val <= 24:
        tenure_group = "Regular"
    elif tenure_val <= 48:
        tenure_group = "Loyal"
    else:
        tenure_group = "Very Loyal"

    df["Tenure_Group_Regular"] = 1 if tenure_group == "Regular" else 0
    df["Tenure_Group_Loyal"] = 1 if tenure_group == "Loyal" else 0
    df["Tenure_Group_Very Loyal"] = 1 if tenure_group == "Very Loyal" else 0

    for col in feature_names:
        if col not in df.columns:
            df[col] = 0

    df = df[feature_names]

    columns_to_scale = ["Tenure_Months", "Monthly_Charges", "Total_Charges", "Avg_Monthly_Spend", "Total_Services"]
    df[columns_to_scale] = scaler.transform(df[columns_to_scale])

    probability = model.predict_proba(df)[0][1]
    churn = "Yes" if probability >= 0.5 else "No"

    if probability >= 0.75:
        risk = "High"
        action = "Assign retention agent and offer 20% discount immediately"
    elif probability >= 0.5:
        risk = "Medium"
        action = "Send personalized discount email and schedule follow-up call"
    elif probability >= 0.3:
        risk = "Low"
        action = "Send satisfaction survey and monitor usage"
    else:
        risk = "Very Low"
        action = "No action needed, customer is happy"

    return {
        "churn": churn,
        "probability": round(probability * 100, 2),
        "risk_level": risk,
        "recommended_action": action
    }


if __name__ == "__main__":
    test_customer = {
        "Gender": "Male",
        "Senior_Citizen": "No",
        "Partner": "No",
        "Dependents": "No",
        "Tenure_Months": 3,
        "Phone_Service": "Yes",
        "Multiple_Lines": "No",
        "Internet_Service": "Fiber optic",
        "Online_Security": "No",
        "Online_Backup": "No",
        "Device_Protection": "No",
        "Tech_Support": "No",
        "Streaming_TV": "Yes",
        "Streaming_Movies": "No",
        "Contract": "Month-to-month",
        "Paperless_Billing": "Yes",
        "Payment_Method": "Electronic check",
        "Monthly_Charges": 85.50,
        "Total_Charges": 256.50
    }

    result = predict_churn(test_customer)
    print("Churn:", result["churn"])
    print("Probability:", result["probability"], "%")
    print("Risk Level:", result["risk_level"])
    print("Action:", result["recommended_action"])