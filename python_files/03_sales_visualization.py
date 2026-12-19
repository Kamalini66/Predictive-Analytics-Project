
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load monthly sales data
df = pd.read_csv("outputs/monthly_sales.csv")

# Convert Month column to datetime
df["Month"] = pd.to_datetime(df["Month"])

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Set graph style
sns.set_style("whitegrid")

# Create sales trend graph
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=df,
    x="Month",
    y="Revenue",
    marker="o",
    linewidth=2.5
)

plt.title("Historical Monthly Sales Revenue Trend",
          fontsize=16, fontweight="bold")

plt.xlabel("Month", fontsize=12)
plt.ylabel("Revenue", fontsize=12)

plt.xticks(rotation=45)
plt.tight_layout()

# Save graph
plt.savefig("outputs/historical_sales_trend.png", dpi=300)

plt.show()

print("Historical sales visualization completed!")
