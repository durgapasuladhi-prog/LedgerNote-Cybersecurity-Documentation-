import sqlite3

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

print("\n===== LEDGERNOTE RISK SEARCH =====")

search_name = input("Enter risk name to search: ")

cursor.execute("""
    SELECT * FROM risks
    WHERE risk_name LIKE ?
""", ('%' + search_name + '%',))

results = cursor.fetchall()

if results:
    print("\nSearch Results:")

    for risk in results:
        print("\nRisk ID:", risk[0])
        print("Risk Name:", risk[1])
        print("Likelihood:", risk[2])
        print("Impact:", risk[3])
        print("Risk Score:", risk[4])
        print("Risk Level:", risk[5])
        print("Recommendation:", risk[6])
else:
    print("\nNo matching risks found.")

connection.close()