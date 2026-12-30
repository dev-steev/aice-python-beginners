# age_calculator.py
# Ask for the user's age, convert it directly with int(input(...)),
# and use it in calculations.

age = int(input("Enter your age: "))

current_year = 2026
estimated_birth_year = current_year - age
years_to_100 = 100 - age

print(f"You are {age} years old.")
print(f"Your estimated birth year is {estimated_birth_year}.")
print(f"You have {years_to_100} years left until you turn 100!")
