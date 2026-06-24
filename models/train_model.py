import os
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# Create models folder
os.makedirs("models", exist_ok=True)

# Dataset path
dataset_path = "data/travel_cost.csv"

# Check dataset exists
if not os.path.exists(dataset_path):
    print(f"Error: {dataset_path} not found!")
    exit()

try:
    # Read CSV
    data = pd.read_csv(dataset_path)

    print("Dataset Loaded Successfully")
    print("Shape:", data.shape)

except Exception as e:
    print("Error reading CSV:")
    print(e)
    exit()

# Display columns
print("\nColumns Found:")
print(data.columns.tolist())

# Required columns
required_columns = [
    "days",
    "distance",
    "hotel_cost",
    "food_cost",
    "transport_cost",
    "total_cost"
]

# Verify columns
missing_columns = [
    col for col in required_columns
    if col not in data.columns
]

if missing_columns:
    print("\nMissing Columns:")
    print(missing_columns)
    exit()

# Features
X = data[
    [
        "days",
        "distance",
        "hotel_cost",
        "food_cost",
        "transport_cost"
    ]
]

# Target
y = data["total_cost"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Metrics
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Performance")
print("-" * 40)
print(f"Mean Absolute Error : {mae:.2f}")
print(f"R2 Score            : {r2:.4f}")

# Save model
model_path = "models/budget_model.pkl"

joblib.dump(
    model,
    model_path
)

print("\nModel Saved Successfully")
print("Location:", model_path)