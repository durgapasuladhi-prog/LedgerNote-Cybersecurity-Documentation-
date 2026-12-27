import sqlite3

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

print("\n===== LEDGERNOTE UPDATE RISK =====")

risk_id = input("Enter Risk ID to update: ")

if not risk_id.isdigit():
    print("Invalid Risk ID.")
else:
    cursor.execute("SELECT * FROM risks WHERE id = ?", (int(risk_id),))
    risk = cursor.fetchone()

    if risk is None:
        print("Risk record not found.")

    else:
        print("Current Risk Name:", risk[1])

        new_name = input("Enter new risk name: ")

        try:
            likelihood = int(input("Enter new likelihood (1-5): "))
            impact = int(input("Enter new impact (1-5): "))

            if not (1 <= likelihood <= 5 and 1 <= impact <= 5):
                print("Likelihood and impact must be between 1 and 5.")

            else:
                score = likelihood * impact

                if score >= 20:
                    level = "CRITICAL"
                    recommendation = "Immediate action required"
                elif score >= 15:
                    level = "HIGH"
                    recommendation = "Implement security controls urgently"
                elif score >= 8:
                    level = "MEDIUM"
                    recommendation = "Monitor and reduce the risk"
                else:
                    level = "LOW"
                    recommendation = "Continue regular monitoring"

                cursor.execute("""
                    UPDATE risks
                    SET risk_name = ?, likelihood = ?, impact = ?,
                        risk_score = ?, risk_level = ?, recommendation = ?
                    WHERE id = ?
                """, (
                    new_name, likelihood, impact,
                    score, level, recommendation, int(risk_id)
                ))

                connection.commit()

                print("\nRisk updated successfully!")
                print("New Risk Score:", score)
                print("New Risk Level:", level)

        except ValueError:
            print("Please enter valid numbers.")

connection.close()