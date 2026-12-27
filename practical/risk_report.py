import sqlite3

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM risks")
records = cursor.fetchall()

print("\n====== LEDGERNOTE RISK DASHBOARD ======")

print("\nTOTAL RISK RECORDS:", len(records))

print("\n====== RISK DETAILS ======")

for risk in records:
    print("\nRisk ID:", risk[0])
    print("Risk Name:", risk[1])
    print("Likelihood:", risk[2])
    print("Impact:", risk[3])
    print("Risk Score:", risk[4])
    print("Risk Level:", risk[5])
    print("Recommendation:", risk[6])

print("\n====== RISK SUMMARY ======")

cursor.execute("""
    SELECT risk_level, COUNT(*)
    FROM risks
    GROUP BY risk_level
""")

summary = cursor.fetchall()

for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
    count = 0

    for row in summary:
        if row[0] == level:
            count = row[1]

    print(level, ":", count)

connection.close()

print("\nRisk dashboard generated successfully!")