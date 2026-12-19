
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load monthly sales data
df = pd.read_csv("outputs/monthly_sales.csv")

# Convert month into datetime
df["Month"] = pd.to_datetime(df["Month"])

# Create numerical time feature
df["Month_Number"] = np.arange(len(df))

# Features and target
X = df[["Month_Number"]]
y = df["Revenue"]

# Split historical data
X_train = X.iloc[:-5]
X_test = X.iloc[-5:]

y_train = y.iloc[:-5]
y_test = y.iloc[-5:]

# Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("MODEL EVALUATION")
print("-----------------------")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Predict next 3 months
future_months = np.arange(len(df), len(df) + 3)
future_X = pd.DataFrame({"Month_Number": future_months})

future_predictions = model.predict(future_X)

future_dates = pd.date_range(
    start=df["Month"].max() + pd.offsets.MonthBegin(1),
    periods=3,
    freq="MS"
)

forecast = pd.DataFrame({
    "Month": future_dates,
    "Predicted_Revenue": future_predictions
})

print("\nNEXT 3 MONTHS SALES FORECAST")
print(forecast)

# Save predictions
forecast.to_csv("outputs/future_sales_forecast.csv", index=False)

# Plot actual and predicted sales
plt.figure(figsize=(12, 6))

plt.plot(
    df["Month"], y,
    marker="o",
    label="Historical Revenue"
)

plt.plot(
    df["Month"].iloc[-5:],
    y_pred,
    marker="s",
    linestyle="--",
    label="Test Predictions"
)

plt.plot(
    future_dates,
    future_predictions,
    marker="^",
    linestyle="--",
    label="Future Forecast"
)

plt.title("Retail Sales Revenue Forecast")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend()
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("outputs/sales_forecast.png", dpi=300)
plt.show()

print("\nPrediction completed successfully!")
