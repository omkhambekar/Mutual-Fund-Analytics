import pandas as pd

files = [
    "data/processed/nav_history_cleaned.csv",
    "data/processed/investor_transactions_cleaned.csv",
    "data/processed/scheme_performance_cleaned.csv"
]

for file in files:
    df = pd.read_csv(file)

    print("\nFILE:", file)
    print("COLUMNS:", df.columns.tolist())
    print("ROWS:", len(df))