
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("outputs/monthly_sales.csv")

df["Month"] = pd.to_datetime(df["Month"])
df["Month_Number"] = np.arange(len(df))

# Split data
train = df.iloc[:-5]
test = df.iloc[-5:]

X_train = train[["Month_Number"]]
y_train = train["Revenue"]

X_test = test[["Month_Number"]]
y_test = test["Revenue"]

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict test values
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("MODEL PERFORMANCE REPORT")
print("========================")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Compare actual and predicted
comparison = pd.DataFrame({
    "Month": test["Month"].dt.strftime("%Y-%m"),
    "Actual Revenue": y_test.values,
    "Predicted Revenue": predictions
})

print("\nActual vs Predicted:")
print(comparison)

comparison.to_csv(
    "outputs/model_evaluation.csv",
    index=False
)

# Visualization
plt.figure(figsize=(11, 6))

plt.plot(
    comparison["Month"],
    comparison["Actual Revenue"],
    marker="o",
    label="Actual Revenue"
)

plt.plot(
    comparison["Month"],
    comparison["Predicted Revenue"],
    marker="s",
    linestyle="--",
    label="Predicted Revenue"
)

plt.title("Actual vs Predicted Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/model_evaluation.png", dpi=300)
plt.show()

print("\nEvaluation completed successfully!")
