def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Positive number enter pannunga.")
        except ValueError:
            print("Invalid input! Number mattum podunga.")

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

print("=== BMI Calculator ===")
weight = get_positive_number("Weight (kg): ")
height = get_positive_number("Height (m): ")

bmi = weight / (height ** 2)
print(f"Your BMI: {bmi:.2f}")
print(f"Category: {get_category(bmi)}")