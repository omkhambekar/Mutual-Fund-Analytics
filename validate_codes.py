import glob
import re
import pandas as pd

# ---------- Load datasets ----------
fund_master = pd.read_csv(glob.glob("data/raw/*fund_master.csv")[0])
nav_history = pd.read_csv(glob.glob("data/raw/*02_nav_history.csv")[0])

# ---------- Show original column names ----------
print("Fund Master Columns:")
print(fund_master.columns.tolist())

print("\nNAV History Columns:")
print(nav_history.columns.tolist())


# ---------- Helpers ----------
def clean_columns(df):
    """Lowercase, trim, and turn spaces/symbols into underscores."""
    df = df.copy()
    df.columns = [
        re.sub(r"[^a-z0-9]+", "_", str(c).strip().lower()).strip("_")
        for c in df.columns
    ]
    return df


def find_code_column(df, name):
    """Find the column that holds the scheme code."""
    # 1) exact match after cleaning
    if "scheme_code" in df.columns:
        return "scheme_code"
    # 2) any column containing both 'scheme' and 'code'
    for c in df.columns:
        if "scheme" in c and "code" in c:
            return c
    # 3) any column containing 'code'
    for c in df.columns:
        if "code" in c:
            return c
    raise KeyError(f"No scheme code column found in {name}. Columns: {df.columns.tolist()}")


def clean_codes(series):
    """Convert codes to clean strings (fixes '119551.0' -> '119551')."""
    return (
        series.dropna()
        .astype(str)
        .str.strip()
        .str.replace(r"\.0$", "", regex=True)
    )


# ---------- Clean column names and detect code columns ----------
fund_master = clean_columns(fund_master)
nav_history = clean_columns(nav_history)

fund_col = find_code_column(fund_master, "fund_master")
nav_col = find_code_column(nav_history, "nav_history")

print(f"\nUsing '{fund_col}' from fund_master")
print(f"Using '{nav_col}' from nav_history")

# ---------- Compare scheme codes ----------
fund_codes = set(clean_codes(fund_master[fund_col]))
nav_codes = set(clean_codes(nav_history[nav_col]))

matching_codes = fund_codes & nav_codes      # present in both files
missing_codes = fund_codes - nav_codes       # in Fund Master, not in NAV History

# ---------- Final output ----------
print("\n* Total unique scheme codes:", len(fund_codes))
print("* Matching scheme codes:", len(matching_codes))
print("* Missing scheme codes:", len(missing_codes))

if missing_codes:
    print("\nMissing scheme codes list:")
    print(sorted(missing_codes))