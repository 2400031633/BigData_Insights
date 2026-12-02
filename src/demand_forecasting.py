
# ============================================================
# BIGDATA INSIGHT
# RETAIL DEMAND FORECASTING USING RANDOM FOREST
# ============================================================

import os
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


# ============================================================
# 1. CREATE REQUIRED FOLDERS
# ============================================================

os.makedirs("data/processed", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("models", exist_ok=True)


# ============================================================
# 2. LOAD CLEANED DATASET
# ============================================================

print("\nLOADING RETAIL DATASET...")

df = pd.read_csv("data/processed/cleaned_retail_data.csv")

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

print("Dataset loaded successfully!")
print("Original records:", len(df))


# ============================================================
# 3. PREPARE DAILY DEMAND
# ============================================================

print("\nPREPARING DAILY DEMAND...")

# Keep valid purchase transactions
df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

df = df.dropna(subset=["InvoiceDate"])

# Extract calendar date
df["Date"] = df["InvoiceDate"].dt.normalize()

# Calculate total quantity sold per day
daily_demand = df.groupby("Date")["Quantity"].sum()

# Create a continuous daily date range
full_date_range = pd.date_range(
    start=daily_demand.index.min(),
    end=daily_demand.index.max(),
    freq="D"
)

# Fill dates without recorded sales with zero
daily_demand = daily_demand.reindex(
    full_date_range,
    fill_value=0
)

daily_demand.index.name = "Date"

print("\nDAILY DEMAND:")
print(daily_demand.head())

print("\nTotal days:", len(daily_demand))


# ============================================================
# 4. CREATE TIME-BASED FEATURES
# ============================================================

print("\nCREATING TIME-BASED FEATURES...")

data = pd.DataFrame({
    "Demand": daily_demand
})

# Calendar features
data["DayOfWeek"] = data.index.day_of_week
data["Month"] = data.index.month
data["DayOfYear"] = data.index.day_of_year

# Previous day demand
data["Lag_1"] = data["Demand"].shift(1)

# Previous 7 days demand
data["Lag_7"] = data["Demand"].shift(7)

# Previous 14 days demand
data["Lag_14"] = data["Demand"].shift(14)

# Average demand over previous 7 days
data["Rolling_7"] = (
    data["Demand"]
    .shift(1)
    .rolling(window=7)
    .mean()
)

# Remove rows with missing lag values
data = data.dropna()

print("\nFEATURE DATA:")
print(data.head())


# ============================================================
# 5. DEFINE INPUT FEATURES AND TARGET
# ============================================================

features = [
    "DayOfWeek",
    "Month",
    "DayOfYear",
    "Lag_1",
    "Lag_7",
    "Lag_14",
    "Rolling_7"
]

X = data[features]
y = data["Demand"]


# ============================================================
# 6. CHRONOLOGICAL TRAIN-TEST SPLIT
# ============================================================

print("\nSPLITTING DATASET...")

# Use the last 30 days for testing
test_days = 30

if len(data) <= test_days:
    raise ValueError(
        "Not enough daily records for a 30-day test period."
    )

split_index = len(data) - test_days

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("Training records:", len(X_train))
print("Testing records:", len(X_test))


# ============================================================
# 7. TRAIN RANDOM FOREST MODEL
# ============================================================

print("\nTRAINING RANDOM FOREST MODEL...")

model = RandomForestRegressor(
    n_estimators=300,
    random_state=42,
    min_samples_leaf=2,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("\nMODEL TRAINING COMPLETED!")


# ============================================================
# 8. MODEL EVALUATION
# ============================================================

predictions = model.predict(X_test)

# Demand cannot be negative
predictions = np.maximum(predictions, 0)

mae = mean_absolute_error(
    y_test,
    predictions
)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

print("\nMODEL EVALUATION:")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))


# Save actual and predicted test results
evaluation_results = pd.DataFrame({
    "Date": y_test.index,
    "Actual_Demand": y_test.values,
    "Predicted_Demand": predictions
})

evaluation_results.to_csv(
    "data/processed/demand_evaluation.csv",
    index=False
)


# ============================================================
# 9. PLOT ACTUAL VS PREDICTED DEMAND
# ============================================================

plt.figure(figsize=(12, 6))

plt.plot(
    y_test.index,
    y_test.values,
    label="Actual Demand"
)

plt.plot(
    y_test.index,
    predictions,
    label="Predicted Demand"
)

plt.title("Actual vs Predicted Retail Demand")
plt.xlabel("Date")
plt.ylabel("Quantity Sold")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/actual_vs_predicted_demand.png",
    dpi=300
)

plt.show()
plt.close()


# ============================================================
# 10. FORECAST NEXT 30 DAYS
# ============================================================

print("\nGENERATING NEXT 30 DAYS FORECAST...")

# Start with the complete historical demand series
history = daily_demand.copy()

future_predictions = []
future_dates = []

for i in range(30):

    # Generate next date
    next_date = history.index[-1] + pd.Timedelta(days=1)

    # Create features for the next date
    values = {
        "DayOfWeek": next_date.day_of_week,
        "Month": next_date.month,
        "DayOfYear": next_date.day_of_year,
        "Lag_1": history.iloc[-1],
        "Lag_7": history.iloc[-7],
        "Lag_14": history.iloc[-14],
        "Rolling_7": history.iloc[-7:].mean()
    }

    # Convert features into DataFrame
    input_data = pd.DataFrame(
        [values],
        columns=features
    )

    # Predict next day's demand
    next_prediction = model.predict(input_data)[0]

    # Demand cannot be negative
    next_prediction = max(0, next_prediction)

    future_predictions.append(next_prediction)
    future_dates.append(next_date)

    # Add prediction to history for recursive forecasting
    history.loc[next_date] = next_prediction


# ============================================================
# 11. SAVE FORECAST RESULTS
# ============================================================

forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Predicted_Demand": future_predictions
})

forecast_df.to_csv(
    "data/processed/demand_forecast.csv",
    index=False
)

print("\nNEXT 30 DAYS FORECAST:")
print(forecast_df.to_string(index=False))

print("\nFORECAST SAVED SUCCESSFULLY!")


# ============================================================
# 12. SAVE DAILY DEMAND DATA
# ============================================================

daily_output = daily_demand.reset_index()

daily_output.columns = [
    "Date",
    "Demand"
]

daily_output.to_csv(
    "data/processed/daily_demand.csv",
    index=False
)


# ============================================================
# 13. PLOT FUTURE DEMAND FORECAST
# ============================================================

plt.figure(figsize=(12, 6))

plt.plot(
    daily_demand.index[-30:],
    daily_demand.values[-30:],
    label="Historical Demand"
)

plt.plot(
    future_dates,
    future_predictions,
    label="Forecasted Demand"
)

plt.title("Retail Demand - Next 30 Days Forecast")
plt.xlabel("Date")
plt.ylabel("Quantity Sold")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/demand_forecast.png",
    dpi=300
)

plt.show()
plt.close()


# ============================================================
# 14. FINAL SUMMARY
# ============================================================

print("\n======================================")
print("DEMAND FORECASTING COMPLETED!")
print("======================================")

print("Algorithm: Random Forest Regressor")
print("Forecast Period: 30 Days")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

print("\nGenerated Files:")
print("1. data/processed/daily_demand.csv")
print("2. data/processed/demand_evaluation.csv")
print("3. data/processed/demand_forecast.csv")
print("4. reports/actual_vs_predicted_demand.png")
print("5. reports/demand_forecast.png")

print("\nALL TASKS COMPLETED SUCCESSFULLY!")
