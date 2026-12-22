
import requests
import pandas as pd
from pathlib import Path

# Create raw data folder
raw_path = Path("data/raw")
raw_path.mkdir(parents=True, exist_ok=True)

# HDFC Top 100 Direct scheme code
scheme_code = 125497

# API URL
url = f"https://api.mfapi.in/mf/{scheme_code}"

# Send API request
response = requests.get(url, timeout=30)

# Check response
response.raise_for_status()

# Convert JSON response
data = response.json()

# Display fund information
print("Fund Name:", data["meta"]["scheme_name"])
print("Fund House:", data["meta"]["fund_house"])

# Convert NAV history into DataFrame
df = pd.DataFrame(data["data"])

print("\nLatest NAV Data:")
print(df.head())

# Save as CSV
df.to_csv(
    raw_path / "hdfc_top100_nav.csv",
    index=False
)

print("\nNAV data saved successfully!")




# Five mutual fund schemes

schemes = {
    "SBI Bluechip": 119556,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120847
}

all_data = []

for fund_name, code in schemes.items():

    print("\nFetching:", fund_name)

    try:
        url = f"https://api.mfapi.in/mf/{code}/latest"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        if not result.get("data"):
            print("NAV not available")
            continue

        latest = result["data"][0]

        all_data.append({
            "Fund Name": result["meta"]["scheme_name"],
            "Scheme Code": code,
            "NAV": latest["nav"],
            "Date": latest["date"]
        })

        print("NAV:", latest["nav"])
        print("Date:", latest["date"])

    except Exception as e:
        print("Error:", e)

# Save all five schemes
if all_data:

    nav_df = pd.DataFrame(all_data)

    nav_df.to_csv(
        "data/raw/five_schemes_nav.csv",
        index=False
    )

    print("\nFive schemes NAV data saved!")

