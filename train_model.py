import pandas as pd
import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


print("Loading dataset...")

df = pd.read_csv("C:\\Users\\kamal\\Downloads\\healthcare\\datasets\\training.csv")

print("Dataset Shape:", df.shape)

# -------------------------
# Find target column
# -------------------------

target_col = "prognosis"

if target_col not in df.columns:
    raise Exception(
        f"Target column '{target_col}' not found"
    )

# -------------------------
# Remove unwanted columns
# -------------------------

drop_cols = []

for col in df.columns:

    if col == target_col:
        continue

    if df[col].dtype == "object":

        drop_cols.append(col)

print("\nDropping text columns:")
print(drop_cols)

# -------------------------
# Feature Selection
# -------------------------

X = df.drop(
    columns=[target_col] + drop_cols,
    errors="ignore"
)

y = df[target_col]

print("\nFeatures:", X.shape[1])
print("Diseases:", y.nunique())

# -------------------------
# Split Data
# -------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -------------------------
# Train Model
# -------------------------

print("\nTraining Random Forest...")

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42
)

model.fit(X_train, y_train)

# -------------------------
# Evaluation
# -------------------------

pred = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    pred
)

print(f"\nAccuracy: {accuracy:.4f}")

# -------------------------
# Save Model
# -------------------------

with open(
    "models/disease_predictor.pkl",
    "wb"
) as f:

    pickle.dump(model, f)

with open(
    "models/symptom_columns.pkl",
    "wb"
) as f:

    pickle.dump(list(X.columns), f)

print("\nModel Saved Successfully!")
print("models/disease_predictor.pkl")
print("models/symptom_columns.pkl")