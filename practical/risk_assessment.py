import sqlite3
import csv
import os

os.makedirs("data", exist_ok=True)
os.makedirs("database", exist_ok=True)

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

csv_file = "data/risk_register.csv"

print("\n===== LEDGERNOTE CYBERSECURITY RISK ASSESSMENT =====")

while True:
    risk_name = input("\nEnter risk name (or type 'done'): ")

    if risk_name.lower() == "done":
        break

    try:
        likelihood = int(input("Enter likelihood (1-5): "))
        impact = int(input("Enter impact (1-5): "))

        if not (1 <= likelihood <= 5 and 1 <= impact <= 5):
            print("Please enter values between 1 and 5.")
            continue

    except ValueError:
        print("Please enter numbers only.")
        continue

    risk_score = likelihood * impact

    if risk_score >= 20:
        risk_level = "CRITICAL"
        recommendation = "Immediate action required"
    elif risk_score >= 15:
        risk_level = "HIGH"
        recommendation = "Implement security controls urgently"
    elif risk_score >= 8:
        risk_level = "MEDIUM"
        recommendation = "Monitor and reduce the risk"
    else:
        risk_level = "LOW"
        recommendation = "Continue regular monitoring"

    cursor.execute("""
        INSERT INTO risks
        (risk_name, likelihood, impact, risk_score,
         risk_level, recommendation)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (risk_name, likelihood, impact, risk_score,
          risk_level, recommendation))

    connection.commit()

    file_exists = os.path.isfile(csv_file)

    with open(csv_file, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(csv_file) == 0:
            writer.writerow([
                "Risk Name", "Likelihood", "Impact",
                "Risk Score", "Risk Level", "Recommendation"
            ])

        writer.writerow([
            risk_name, likelihood, impact,
            risk_score, risk_level, recommendation
        ])

    print("\nRisk recorded successfully!")
    print("Risk Score:", risk_score)
    print("Risk Level:", risk_level)
    print("Recommendation:", recommendation)

connection.close()

print("\nRisk assessment completed!")
print("Data saved in CSV and SQLite database.")