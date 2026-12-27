def get_risk_name():
    while True:
        name = input("Enter risk name: ").strip()

        if name:
            return name

        print("Error: Risk name cannot be empty.")


def get_rating(field):
    while True:
        try:
            value = int(input(f"Enter {field} (1-5): "))

            if 1 <= value <= 5:
                return value

            print("Error: Enter a number between 1 and 5.")

        except ValueError:
            print("Error: Please enter numbers only.")


print("\n===== LEDGERNOTE INPUT VALIDATION =====")

risk_name = get_risk_name()
likelihood = get_rating("likelihood")
impact = get_rating("impact")

risk_score = likelihood * impact

print("\nInput Validation Successful!")
print("Risk Name:", risk_name)
print("Likelihood:", likelihood)
print("Impact:", impact)
print("Risk Score:", risk_score)
