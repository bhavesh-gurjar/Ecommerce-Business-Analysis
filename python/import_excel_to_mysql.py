import pandas as pd
from sqlalchemy import create_engine

# Excel file read
file_path = "data/raw/cleaned/Superstore_Cleaned.xlsx"
df = pd.read_excel(file_path, sheet_name="Sample - Superstore")

# MySQL connection
username = "root"
password = "bhavesh@800"
host = "localhost"
database = "ecommerce_analysis"

from sqlalchemy.engine import URL

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="ecommerce_analysis"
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





