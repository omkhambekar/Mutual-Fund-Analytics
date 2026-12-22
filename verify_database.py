
import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

cursor = conn.cursor()

# Get all database tables
cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
ORDER BY name
""")

tables = cursor.fetchall()

print("DATABASE TABLES:")

for table in tables:

    table_name = table[0]

    print("\nTable:", table_name)

    cursor.execute(
        f"SELECT COUNT(*) FROM [{table_name}]"
    )

    count = cursor.fetchone()[0]

    print("Total Records:", count)

conn.close()

print("\nDatabase verification completed!")
