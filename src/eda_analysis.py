
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

# Total customers
total_customers = df["customerID"].nunique()

# Churned customers
churned_customers = (df["Churn"] == "Yes").sum()

# Retained customers
retained_customers = (df["Churn"] == "No").sum()

# Churn rate
churn_rate = (churned_customers / total_customers) * 100

# Retention rate
retention_rate = (retained_customers / total_customers) * 100

# Average monthly charges
avg_monthly_charges = df["MonthlyCharges"].mean()

# Total revenue
total_revenue = df["TotalCharges"].sum()

print("CUSTOMER CHURN ANALYSIS")
print("-----------------------")
print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)
print("Churn Rate:", round(churn_rate, 2), "%")
print("Retention Rate:", round(retention_rate, 2), "%")
print("Average Monthly Charges:", round(avg_monthly_charges, 2))
print("Total Charges Revenue:", round(total_revenue, 2))

