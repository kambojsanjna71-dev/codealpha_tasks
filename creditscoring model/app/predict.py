import joblib
import pandas as pd

# Load saved files only once
model = joblib.load("model/credit_model.pkl")
scaler = joblib.load("model/scaler.pkl")
label_encoders = joblib.load("model/label_encoders.pkl")


def predict_credit_risk(data):
    # Convert input into DataFrame
    df = pd.DataFrame([data])

    # Encode categorical columns
    categorical_cols = [
        "Sex",
        "Housing",
        "Saving accounts",
        "Checking account",
        "Purpose"
    ]

    for col in categorical_cols:
        if col in label_encoders:
            if df[col].iloc[0] not in label_encoders[col].classes_:
                return f"Invalid value '{df[col].iloc[0]}' for {col}"
            df[col] = label_encoders[col].transform(df[col])

    # Scale numerical features
    df = scaler.transform(df)

    # Predict
    prediction = model.predict(df)[0]

    # Return readable result
    return "Good Credit Risk" if prediction == 1 else "Bad Credit Risk"