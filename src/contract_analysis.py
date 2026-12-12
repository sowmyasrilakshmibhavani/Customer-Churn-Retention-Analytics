
import pandas as pd

df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

# Customer count by contract and churn
contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"]
)

# Calculate churn percentage
contract_churn["Total Customers"] = (
    contract_churn["No"] + contract_churn["Yes"]
)

contract_churn["Churn Rate (%)"] = (
    contract_churn["Yes"] /
    contract_churn["Total Customers"] * 100
)

print("CHURN ANALYSIS BY CONTRACT")
print(contract_churn.round(2))

# Save results
contract_churn.to_csv(
    "reports/contract_churn_analysis.csv"
)

print("\nReport saved successfully!")
