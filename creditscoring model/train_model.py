# ==========================
# Credit Scoring Model
# ==========================

import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print("Hello! Credit Scoring Model is running.")

# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("data/german_credit_data_updated.csv")

# Remove unnecessary index column (if present)
if "Unnamed: 0" in df.columns:
    df = df.drop("Unnamed: 0", axis=1)

# Fill missing values
df["Saving accounts"] = df["Saving accounts"].fillna("Unknown")
df["Checking account"] = df["Checking account"].fillna("Unknown")

# ==========================
# Display Dataset Information
# ==========================

print("\nFirst 5 Rows:")
print(df.head())

print("\nShape:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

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

label_encoders = {}

for column in categorical_columns:
    encoder = LabelEncoder()
    df[column] = encoder.fit_transform(df[column])
    label_encoders[column] = encoder

print("\nEncoded Dataset:")
print(df.head())

# ==========================
# Features and Target
# ==========================

X = df.drop("Credit Risk", axis=1)
y = df["Credit Risk"]

# ==========================
# Train-Test Split
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================
# Feature Scaling
# ==========================

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ==========================
# Train Logistic Regression
# ==========================

model = LogisticRegression(
    max_iter=3000,
    random_state=42
)

model.fit(X_train, y_train)

# ==========================
# Predictions
# ==========================

y_pred = model.predict(X_test)

# ==========================
# Model Evaluation
# ==========================

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nFinal Columns:")
print(list(df.columns))

# ==========================
# Save Model, Scaler & Encoders
# ==========================

joblib.dump(model, "model/credit_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")
joblib.dump(label_encoders, "model/label_encoders.pkl")

print("\n✅ Model saved successfully!")
print("✅ Scaler saved successfully!")
print("✅ Label encoders saved successfully!")