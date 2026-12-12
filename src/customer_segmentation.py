
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

# Create customer value segments based on TotalCharges
df["CustomerSegment"] = pd.qcut(
    df["TotalCharges"].rank(method="first"),
    q=3,
    labels=["Low Value", "Medium Value", "High Value"]
)

# Analyze each segment
segmentation = df.groupby(
    "CustomerSegment", observed=False
).agg(
    Total_Customers=("customerID", "count"),
    Total_Revenue=("TotalCharges", "sum"),
    Average_Revenue=("TotalCharges", "mean"),
    Churned_Customers=(
        "Churn",
        lambda x: (x == "Yes").sum()
    )
)

# Calculate churn rate
segmentation["Churn_Rate_Percent"] = (
    segmentation["Churned_Customers"] /
    segmentation["Total_Customers"] * 100
)

print("CUSTOMER VALUE SEGMENTATION")
print("---------------------------")
print(segmentation.round(2))

# Save report
segmentation.to_csv(
    "reports/customer_segmentation.csv"
)

print("\nCustomer segmentation report saved successfully!")
