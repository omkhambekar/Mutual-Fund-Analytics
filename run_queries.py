
import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

cursor = conn.cursor()

queries = [
    ("Total NAV Records",
     "SELECT COUNT(*) FROM stg_nav_history"),

    ("Average NAV",
     "SELECT AVG(nav) FROM stg_nav_history"),

    ("Highest NAV",
     "SELECT MAX(nav) FROM stg_nav_history"),

    ("Lowest NAV",
     "SELECT MIN(nav) FROM stg_nav_history"),

    ("Total Transaction Amount",
     "SELECT SUM(amount) FROM stg_transactions"),

    ("Total Transactions",
     "SELECT COUNT(*) FROM stg_transactions"),

    ("Transactions by Type",
     """SELECT transaction_type, COUNT(*)
        FROM stg_transactions
        GROUP BY transaction_type"""),

    ("KYC Status",
     """SELECT kyc_status, COUNT(*)
        FROM stg_transactions
        GROUP BY kyc_status"""),

    ("Average Expense Ratio",
     "SELECT AVG(expense_ratio) FROM stg_performance"),

    ("Expense Ratio Below 1%",
     """SELECT *
        FROM stg_performance
        WHERE expense_ratio < 1""")
]

for title, query in queries:

    print("\n", title)

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

conn.close()
