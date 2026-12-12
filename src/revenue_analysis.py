
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

# Overall revenue KPIs
total_revenue = df["TotalCharges"].sum()
monthly_revenue = df["MonthlyCharges"].sum()

# Revenue by churn status
revenue_analysis = df.groupby("Churn").agg(
    Total_Customers=("customerID", "count"),
    Total_Revenue=("TotalCharges", "sum"),
    Monthly_Revenue=("MonthlyCharges", "sum"),
    Average_Monthly_Charges=("MonthlyCharges", "mean")
)

print("OVERALL REVENUE ANALYSIS")
print("------------------------")
print("Total Revenue:", round(total_revenue, 2))
print("Monthly Recurring Revenue:", round(monthly_revenue, 2))

print("\nREVENUE BY CUSTOMER STATUS")
print("--------------------------")
print(revenue_analysis.round(2))

# Monthly revenue at risk from churned customers
revenue_at_risk = df.loc[
    df["Churn"] == "Yes", "MonthlyCharges"
].sum()

print("\nMONTHLY REVENUE AT RISK:", round(revenue_at_risk, 2))

# Save report
revenue_analysis.to_csv(
    "reports/revenue_analysis.csv"
)

print("\nRevenue report saved successfully!")
