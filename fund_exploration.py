
import pandas as pd

# Load fund master dataset
df = pd.read_csv("data/raw/fund_master.csv")

# Display column names
print("Columns:")
print(df.columns.tolist())

# Display first five rows
print("\nFirst 5 Rows:")
print(df.head())

# Display unique values for each column
for column in df.columns:

    print("\nColumn:", column)

    if df[column].nunique() < 100:
        print(df[column].dropna().unique())
