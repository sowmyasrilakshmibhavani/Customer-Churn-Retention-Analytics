
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/customer_churn_cleaned.csv")

# Services to analyze
services = [
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies"
]

for service in services:

    analysis = df.groupby(service)["Churn"].agg(
        Total_Customers="count",
        Churned_Customers=lambda x: (x == "Yes").sum()
    )

    analysis["Churn_Rate_Percent"] = (
        analysis["Churned_Customers"] /
        analysis["Total_Customers"] * 100
    )

    print("\nChurn Analysis:", service)
    print(analysis.round(2))

    # Save individual reports
    filename = f"reports/{service.lower()}_churn.csv"
    analysis.to_csv(filename)

print("\nAll service analysis reports saved successfully!")
