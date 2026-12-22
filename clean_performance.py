
import pandas as pd
import os

# 1. Read original CSV
df = pd.read_csv("data/raw/scheme_performance.csv")

print("Original rows:", len(df))

# 2. Display columns
print("\nAvailable Columns:")
print(df.columns.tolist())

# 3. Find return columns
return_cols = [
    col for col in df.columns
    if "return" in col.lower()
]

print("\nReturn Columns:")
print(return_cols)

# 4. Convert return values into numeric
for col in return_cols:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# 5. Convert expense ratio into numeric
df["expense_ratio_pct"] = pd.to_numeric(
    df["expense_ratio_pct"],
    errors="coerce"
)

# 6. Flag expense ratio anomalies
df["expense_anomaly"] = ~df[
    "expense_ratio_pct"
].between(0.1, 2.5)

# 7. Display anomaly information
print("\nExpense Ratio Anomalies:")
print(df["expense_anomaly"].value_counts())

print("\nInvalid Return Values:")
for col in return_cols:
    print(col, df[col].isna().sum())

# 8. Create processed folder
os.makedirs("data/processed", exist_ok=True)

# 9. Save cleaned file
df.to_csv(
    "data/processed/scheme_performance_cleaned.csv",
    index=False
)

print("\nPerformance cleaning completed!")
print("Final rows:", len(df))
print("File saved successfully!")
