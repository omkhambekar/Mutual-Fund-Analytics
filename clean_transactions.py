
import pandas as pd
import os

# 1. Read original CSV
df = pd.read_csv("data/raw/investor_transactions.csv")

print("Original rows:", len(df))

# 2. Display available columns
print("Columns:", df.columns.tolist())

# 3. Standardise transaction type
df["transaction_type"] = (
    df["transaction_type"]
    .astype("string")
    .str.strip()
    .str.lower()
)

df["transaction_type"] = df["transaction_type"].replace({
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "redemption": "Redemption"
})

# 4. Convert amount into numeric
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"],
    errors="coerce"
)

# 5. Remove invalid or non-positive amounts
df = df.dropna(subset=["amount_inr"])
df = df[df["amount_inr"] > 0]

# 6. Convert transaction date
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce",
    dayfirst=True
)

df = df.dropna(subset=["transaction_date"])

# 7. Standardise KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# 8. Check KYC values
print("\nKYC Status Values:")
print(df["kyc_status"].value_counts(dropna=False))

# 9. Check transaction types
print("\nTransaction Types:")
print(df["transaction_type"].value_counts(dropna=False))

# 10. Create processed folder
os.makedirs("data/processed", exist_ok=True)

# 11. Save cleaned file
df.to_csv(
    "data/processed/investor_transactions_cleaned.csv",
    index=False
)

print("\nTransaction cleaning completed!")
print("Final rows:", len(df))
print("File saved successfully!")
