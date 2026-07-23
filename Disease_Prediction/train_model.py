import pandas as pd
import pickle
import os

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# -------------------------
# Load Dataset
# -------------------------
df = pd.read_csv("data/Training.csv")

# Remove unwanted columns if any
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# -------------------------
# Prepare Data
# -------------------------
X = df.drop("prognosis", axis=1)
y = df["prognosis"]

encoder = LabelEncoder()
y = encoder.fit_transform(y)

# -------------------------
# Train Model
# -------------------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# -------------------------
# Create model folder
# -------------------------
os.makedirs("model", exist_ok=True)

# -------------------------
# Save Model
# -------------------------
with open("model/model.pkl", "wb") as f:
    pickle.dump(model, f)

# -------------------------
# Save Symptoms
# -------------------------
with open("model/symptoms.pkl", "wb") as f:
    pickle.dump(list(X.columns), f)

# -------------------------
# Save Disease Names
# -------------------------
with open("model/classes.pkl", "wb") as f:
    pickle.dump(encoder.classes_, f)

print("✅ Model saved successfully!")
print("✅ Symptoms:", len(X.columns))
print("✅ Diseases:", len(encoder.classes_))