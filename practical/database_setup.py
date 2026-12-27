import sqlite3
import os

os.makedirs("database", exist_ok=True)

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS risks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    risk_name TEXT NOT NULL,
    likelihood INTEGER NOT NULL,
    impact INTEGER NOT NULL,
    risk_score INTEGER NOT NULL,
    risk_level TEXT NOT NULL,
    recommendation TEXT
)
""")

connection.commit()
connection.close()

print("LedgerNote Database Created Successfully!")
print("Risk table created successfully!")