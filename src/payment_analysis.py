
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

# Analyze churn by payment method
payment_analysis = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"]
)

# Ensure both churn categories exist
payment_analysis = payment_analysis.reindex(
    columns=["No", "Yes"],
    fill_value=0
)

# Calculate total customers
payment_analysis["Total Customers"] = (
    payment_analysis["No"] + payment_analysis["Yes"]
)

# Calculate churn rate
payment_analysis["Churn Rate (%)"] = (
    payment_analysis["Yes"] /
    payment_analysis["Total Customers"] * 100
)

# Sort by highest churn rate
payment_analysis = payment_analysis.sort_values(
    by="Churn Rate (%)",
    ascending=False
)

print("CHURN ANALYSIS BY PAYMENT METHOD")
print("--------------------------------")
print(payment_analysis.round(2))

# Save report
payment_analysis.to_csv(
    "reports/payment_churn_analysis.csv"
)

print("\nPayment analysis report saved successfully!")
