
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("bluestock_mf.db")

cursor = conn.cursor()

# Enable foreign key checking
cursor.execute("PRAGMA foreign_keys = ON")

# 1. Fund Dimension
cursor.execute("""
CREATE TABLE IF NOT EXISTS dim_fund (
    fund_id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code INTEGER UNIQUE,
    fund_name TEXT
)
""")

# 2. Date Dimension
cursor.execute("""
CREATE TABLE IF NOT EXISTS dim_date (
    date_id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT UNIQUE,
    day INTEGER,
    month INTEGER,
    year INTEGER
)
""")

# 3. NAV Fact
cursor.execute("""
CREATE TABLE IF NOT EXISTS fact_nav (
    nav_id INTEGER PRIMARY KEY AUTOINCREMENT,
    fund_id INTEGER,
    date_id INTEGER,
    nav REAL CHECK(nav > 0),
    FOREIGN KEY (fund_id) REFERENCES dim_fund(fund_id),
    FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
)
""")

# 4. Transactions Fact
cursor.execute("""
CREATE TABLE IF NOT EXISTS fact_transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    fund_id INTEGER,
    transaction_date TEXT,
    transaction_type TEXT,
    amount REAL,
    kyc_status TEXT,
    FOREIGN KEY (fund_id) REFERENCES dim_fund(fund_id)
)
""")

# 5. Performance Fact
cursor.execute("""
CREATE TABLE IF NOT EXISTS fact_performance (
    performance_id INTEGER PRIMARY KEY AUTOINCREMENT,
    fund_id INTEGER,
    expense_ratio REAL,
    FOREIGN KEY (fund_id) REFERENCES dim_fund(fund_id)
)
""")

# 6. AUM Fact
cursor.execute("""
CREATE TABLE IF NOT EXISTS fact_aum (
    aum_id INTEGER PRIMARY KEY AUTOINCREMENT,
    fund_id INTEGER,
    aum REAL,
    FOREIGN KEY (fund_id) REFERENCES dim_fund(fund_id)
)
""")

conn.commit()

print("Database and six tables created successfully!")

conn.close()

