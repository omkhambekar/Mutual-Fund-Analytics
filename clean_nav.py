
import pandas as pd
import os

# 1. Read original CSV
df = pd.read_csv("data/raw/nav_history.csv")

print("Original rows:", len(df))

# 2. Convert date into datetime
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce",
    dayfirst=True
)

# Remove invalid dates
df = df.dropna(subset=["date"])

# 3. Sort by AMFI code and date
df = df.sort_values(
    ["amfi_code", "date"]
)

# 4. Convert NAV into numeric format
df["nav"] = pd.to_numeric(
    df["nav"],
    errors="coerce"
)

# 5. Forward fill missing NAV
df["nav"] = df.groupby(
    "amfi_code"
)["nav"].ffill()

# 6. Remove duplicate records
df = df.drop_duplicates(
    subset=["amfi_code", "date"]
)

# 7. Validate NAV greater than zero
df = df.dropna(subset=["nav"])
df = df[df["nav"] > 0]

# 8. Create processed folder
os.makedirs("data/processed", exist_ok=True)

# 9. Save cleaned CSV
df.to_csv(
    "data/processed/nav_history_cleaned.csv",
    index=False
)

print("\nNAV cleaning completed!")
print("Final rows:", len(df))
print("Missing values:")
print(df.isnull().sum())
print("\nCleaned file saved successfully!")
