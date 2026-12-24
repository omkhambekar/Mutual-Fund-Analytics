
import pandas as pd
from pathlib import Path

# Folder containing CSV files
data_path = Path("data/raw")

# Find all CSV files
files = list(data_path.glob("*.csv"))

print("Total CSV files:", len(files))

# Load each dataset
for file in files:

    print("\n" + "=" * 50)
    print("Dataset:", file.name)

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

print("\nAll datasets loaded successfully!")

