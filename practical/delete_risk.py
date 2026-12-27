import sqlite3

connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

print("\n===== LEDGERNOTE DELETE RISK =====")

risk_id = input("Enter Risk ID to delete: ")

if not risk_id.isdigit():
    print("Invalid Risk ID.")

else:
    cursor.execute("SELECT * FROM risks WHERE id = ?", (int(risk_id),))
    risk = cursor.fetchone()

    if risk is None:
        print("Risk record not found.")

    else:
        print("\nRisk Name:", risk[1])
        print("Risk Level:", risk[5])

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":
            cursor.execute(
                "DELETE FROM risks WHERE id = ?",
                (int(risk_id),)
            )

            connection.commit()
            print("\nRisk deleted successfully!")

        else:
            print("\nDeletion cancelled.")

connection.close()