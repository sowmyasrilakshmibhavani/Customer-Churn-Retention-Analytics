
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from getpass import getpass

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/customer_churn_cleaned.csv"
)

# PostgreSQL credentials
username = "postgres"
password = getpass("Enter PostgreSQL password: ")

# Database connection
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=username,
    password=password,
    host="localhost",
    port=5432,
    database="customer_churn_db"
)

engine = create_engine(connection_url)

try:
    # Import data into PostgreSQL
    df.to_sql(
        "customer_churn",
        engine,
        if_exists="replace",
        index=False
    )

    print("Dataset imported successfully!")

    # Verify records
    result = pd.read_sql(
        "SELECT COUNT(*) AS total_customers FROM customer_churn",
        engine
    )

    print(result)

except Exception as error:
    print("Import failed!")
    print(error)

finally:
    engine.dispose()
