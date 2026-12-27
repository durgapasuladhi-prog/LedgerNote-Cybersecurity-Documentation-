import sqlite3

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT * FROM risks
    WHERE risk_level IN ('CRITICAL', 'HIGH')
    ORDER BY risk_score DESC
""")

alerts = cursor.fetchall()

print("\n===== LEDGERNOTE SECURITY ALERTS =====")

if alerts:
    for risk in alerts:
        print("\n⚠️ SECURITY ALERT!")
        print("Risk Name:", risk[1])
        print("Risk Score:", risk[4])
        print("Risk Level:", risk[5])
        print("Recommendation:", risk[6])
        print("----------------------------")
else:
    print("No HIGH or CRITICAL risks found.")

connection.close()