import joblib
import pandas as pd

# ==========================
# Load Saved Files
# ==========================

model = joblib.load("model/credit_model.pkl")
scaler = joblib.load("model/scaler.pkl")
label_encoders = joblib.load("model/label_encoders.pkl")

print("✅ Model loaded successfully!")
print("✅ Scaler loaded successfully!")
print("✅ Label encoders loaded successfully!")

# ==========================
# Sample Applicant Data
# ==========================

sample_data = {
    "Age": 35,
    "Sex": "male",
    "Job": 2,
    "Housing": "own",
    "Saving accounts": "little",
    "Checking account": "moderate",
    "Credit amount": 5000,
    "Duration": 24,
    "Purpose": "car"
}

# Convert to DataFrame
sample_df = pd.DataFrame([sample_data])

# ==========================
# Encode Categorical Columns
# ==========================

categorical_columns = [
    "Sex",
    "Housing",
    "Saving accounts",
    "Checking account",
    "Purpose"
]

for column in categorical_columns:
    sample_df[column] = label_encoders[column].transform(sample_df[column])

# ==========================
# Scale Features
# ==========================

sample_scaled = scaler.transform(sample_df)

# ==========================
# Make Prediction
# ==========================

prediction = model.predict(sample_scaled)

print("\nPrediction Result:")

if prediction[0] == 1:
    print("✅ Low Credit Risk")
else:
    print("⚠ High Credit Risk")