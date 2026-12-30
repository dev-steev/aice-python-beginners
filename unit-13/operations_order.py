# operations_order.py
# Demonstrating order of operations (PEMDAS) and augmented assignment operators

# --- Part 1: How Parentheses Change the Result ---
# Without parentheses, multiplication happens before addition
result_without_parentheses = 10 + 5 * 2
print(f"Without parentheses (10 + 5 * 2): {result_without_parentheses}")

# With parentheses, addition happens first
result_with_parentheses = (10 + 5) * 2
print(f"With parentheses ((10 + 5) * 2): {result_with_parentheses}")

# Another example using exponentiation and division
calc_default = 20 - 4 ** 2 / 2
calc_grouped = (20 - 4) ** 2 / 2
print(f"Default order (20 - 4 ** 2 / 2): {calc_default}")
print(f"Grouped order ((20 - 4) ** 2 / 2): {calc_grouped}")

print("-" * 40)

# --- Part 2: Score Tracker using Augmented Assignment Operators ---
score = 100
print(f"Starting score: {score}")

# Addition assignment (+=): Player collects bonus coins
score += 50
print(f"After collecting bonus coins (+= 50): {score}")

# Subtraction assignment (-=): Player takes damage / loses points
score -= 25
print(f"After hitting an obstacle (-= 25): {score}")

# Multiplication assignment (*=): Player activates a 2x score multiplier
score *= 2
print(f"After activating 2x multiplier (*= 2): {score}")

# Final score summary
print(f"Final score: {score}")
