
import pandas as pd
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Load environment variables
load_dotenv()

# Excel file read
file_path = "data/raw/cleaned/Superstore_Cleaned.xlsx"
df = pd.read_excel(file_path, sheet_name="Sample - Superstore")

# MySQL connection details
username = os.getenv("DB_USERNAME")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = int(os.getenv("DB_PORT", 3306))
database = os.getenv("DB_NAME")

# Check database credentials
if not all([username, password, host, database]):
    raise ValueError("Database credentials missing. Check your .env file.")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host=host,
    port=port,
    database=database
)

engine = create_engine(connection_url)

print("Connecting to MySQL...")

# Import data
df.to_sql(
    name="superstore",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Data imported successfully!")
print("Total records imported:", len(df))

engine.dispose()








