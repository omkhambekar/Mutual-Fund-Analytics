
import pandas as pd
import sqlite3

# Connect to database
conn = sqlite3.connect("bluestock_mf.db")

# List of cleaned CSV files and table names
files = {
    "data/processed/nav_history_cleaned.csv": "stg_nav_history",
    "data/processed/investor_transactions_cleaned.csv": "stg_transactions",
    "data/processed/scheme_performance_cleaned.csv": "stg_performance"
}

# Load each CSV
for file, table in files.items():

    df = pd.read_csv(file)

    df.to_sql(
        table,
        conn,
        if_exists="replace",
        index=False
    )

    print(table, "loaded successfully")
    print("Rows:", len(df))

conn.close()

print("\nAll three datasets loaded into SQLite!")
