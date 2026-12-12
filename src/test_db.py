
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

# PostgreSQL connection details
username = "postgres"
password = getpass("Enter PostgreSQL password: ")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=username,
    password=password,
    host="localhost",
    port=5432,
    database="customer_churn_db"
)

try:
    engine = create_engine(connection_url)

    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("PostgreSQL Connection Successful!")
        print(result.scalar())

except Exception as error:
    print("Connection Failed!")
    print(error)

