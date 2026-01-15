# -*- coding: utf-8 -*-
"""
BMI Calculator
Author: Sujeet
Description: Calculates Body Mass Index (BMI) based on user input for weight and height.
"""

def calculate_bmi(weight, height):
    """
    Calculate BMI given weight and height.

    Args:
        weight (float): Weight in kilograms
        height (float): Height in centimeters

    Returns:
        float: Calculated BMI
    """
    return weight / (height / 100) ** 2

def get_bmi_category(bmi):
    """
    Determine BMI category based on WHO classification.

    Args:
        bmi (float): Body Mass Index

    Returns:
        str: BMI category
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("=== Welcome to BMI Calculator ===\n")

    while True:
        try:
            weight = float(input("Enter your weight in kilograms (kg): "))
            height = float(input("Enter your height in centimeters (cm): "))

            if weight <= 0 or height <= 0:
                print("❌ Weight and height must be positive numbers. Try again.\n")
                continue

            bmi = calculate_bmi(weight, height)
            category = get_bmi_category(bmi)

            print(f"\n✅ Your BMI is: {bmi:.2f}")
            print(f"🏷 BMI Category: {category}\n")

        except ValueError:
            print("❌ Invalid input! Please enter numeric values.\n")
            continue

        # Ask if user wants to calculate again
        cont = input("Do you want to calculate again? (y/n): ").strip().lower()
        if cont != 'y':
            print("\nThank you for using BMI Calculator. Goodbye!")
            break
        print("")  # extra line for readability

if __name__ == "__main__":
    main()
