
import pandas as pd

# Load raw dataset
df = pd.read_csv("data/raw/Telco-Customer-Churn.csv")

print("Original Dataset Shape:", df.shape)

# Remove unwanted spaces
df.columns = df.columns.str.strip()

# Clean TotalCharges
df["TotalCharges"] = df["TotalCharges"].astype(str).str.strip()

# Convert blank values to zero
df["TotalCharges"] = df["TotalCharges"].replace("", "0")

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Verify missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Check data types
print("\nUpdated Data Types:")
print(df.dtypes)

# Check duplicates
print("\nDuplicate Rows:", df.duplicated().sum())

# Save cleaned dataset
df.to_csv(
    "data/processed/customer_churn_cleaned.csv",
    index=False
)

print("\nCleaned Dataset Shape:", df.shape)
print("Cleaned dataset saved successfully!")
