# arithmetic_practice.py
# Demonstrating Python's seven arithmetic operators with realistic data

# 1. Addition (+): Total monthly income from salary and freelance work
salary = 4500.00
freelance_income = 850.50
total_income = salary + freelance_income
print(f"Addition (+) - Total monthly income: ${total_income:.2f}")

# 2. Subtraction (-): Remaining balance after paying monthly expenses
monthly_expenses = 3120.75
remaining_balance = total_income - monthly_expenses
print(f"Subtraction (-) - Remaining balance: ${remaining_balance:.2f}")

# 3. Multiplication (*): Annual cost of a cloud hosting subscription
monthly_hosting_cost = 49.99
months_in_year = 12
annual_hosting_cost = monthly_hosting_cost * months_in_year
print(f"Multiplication (*) - Annual hosting cost: ${annual_hosting_cost:.2f}")

# 4. Division (/): Splitting a restaurant bill evenly among friends
total_bill = 156.00
number_of_friends = 5
cost_per_person = total_bill / number_of_friends
print(f"Division (/) - Bill per person: ${cost_per_person:.2f}")

# 5. Floor Division (//): Number of full boxes of notebooks that can be packed
total_notebooks = 58
notebooks_per_box = 12
full_boxes = total_notebooks // notebooks_per_box
print(f"Floor Division (//) - Full boxes packed: {full_boxes} boxes")

# 6. Modulus (%): Leftover notebooks that don't fill a complete box
leftover_notebooks = total_notebooks % notebooks_per_box
print(f"Modulus (%) - Leftover notebooks: {leftover_notebooks} notebooks")

# 7. Exponentiation (**): Compound interest growth over 3 years
principal = 1000.00
annual_rate = 0.05  # 5% interest rate
years = 3
future_value = principal * ((1 + annual_rate) ** years)
print(f"Exponentiation (**) - Investment value after {years} years: ${future_value:.2f}")
