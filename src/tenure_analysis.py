
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

# Create customer tenure groups
bins = [0, 13, 25, 37, 49, 61, 73]

labels = [
    "0-12 Months",
    "13-24 Months",
    "25-36 Months",
    "37-48 Months",
    "49-60 Months",
    "61-72 Months"
]

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=bins,
    labels=labels,
    right=False
)

# Analyze churn by tenure
tenure_analysis = pd.crosstab(
    df["TenureGroup"],
    df["Churn"]
)

# Add total customers
tenure_analysis["Total Customers"] = (
    tenure_analysis["No"] + tenure_analysis["Yes"]
)

# Calculate churn rate
tenure_analysis["Churn Rate (%)"] = (
    tenure_analysis["Yes"] /
    tenure_analysis["Total Customers"] * 100
)

print("CUSTOMER CHURN BY TENURE")
print("------------------------")
print(tenure_analysis.round(2))

# Save report
tenure_analysis.to_csv(
    "reports/tenure_churn_analysis.csv"
)

print("\nTenure analysis report saved successfully!")
