import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("sales_data.csv")

# Display dataset
print("Dataset:")
print(data)

# Set style
sns.set(style="whitegrid")

# -----------------------------
# Line Chart - Sales Trend
# -----------------------------
plt.figure(figsize=(8,5))
plt.plot(data["Month"], data["Sales"], marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("sales_trend.png")
plt.show()

# -----------------------------
# Bar Chart - Profit Analysis
# -----------------------------
plt.figure(figsize=(8,5))
sns.barplot(x="Month", y="Profit", data=data)
plt.title("Monthly Profit Analysis")
plt.savefig("profit_analysis.png")
plt.show()

# -----------------------------
# Pie Chart - Sales Distribution
# -----------------------------
plt.figure(figsize=(8,5))
plt.pie(data["Sales"], labels=data["Month"], autopct='%1.1f%%')
plt.title("Sales Distribution")
plt.savefig("sales_distribution.png")
plt.show()

print("Charts generated successfully!")