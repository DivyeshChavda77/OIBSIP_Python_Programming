
"""
Takes validated float input between min_val and max_val.
Keeps asking until user enters a valid number.
"""

def get_positive_float(prompt, min_val, max_val, max_attempts=5):
    for _ in range(max_attempts):
        try:
            value = float(input(prompt))

            if min_val <= value <= max_val:
                return value
            else:
                print(f"⚠ Please enter a value between {min_val} and {max_val}.")

        except ValueError:
            print("⚠ Invalid input. Please enter a number.")

    print("❌ Too many invalid attempts.")
    return None



def calculate_bmi(weight, height):

# Calculates BMI using formula: BMI = weight / (height^2)
   
    return weight / (height ** 2)


def categorize_bmi(bmi):
   
# Categorizes BMI based on standard ranges.
  
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def main():
    print("=== BMI Calculator ===")

    # User Input with validation
    weight = get_positive_float("Enter your weight in kg (20–300): ", 20, 300)
    height = get_positive_float("Enter your height in meters (0.5–2.5): ", 0.5, 2.5)

    # BMI Calculation
    bmi = calculate_bmi(weight, height)

    # Categorization
    category = categorize_bmi(bmi)

    # Output
    print("\n--- Result ---")
    print(f"Your BMI is: {bmi:.2f}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()
