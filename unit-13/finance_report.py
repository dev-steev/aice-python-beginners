# finance_report.py
# A short quarterly financial report demonstrating built-in functions,
# the math module, and formatted numerical output.

import math

# Monthly revenue figures for Q1 (in USD)
revenues = [12450.75, 15820.50, 14310.25]

# Built-in functions: sum(), max(), min(), len()
total_revenue = sum(revenues)
highest_month = max(revenues)
lowest_month = min(revenues)
average_revenue = total_revenue / len(revenues)

# Math module functions: math.ceil() and math.sqrt()
# Example: rounding the average up to the next whole dollar for budgeting
budget_target = math.ceil(average_revenue)
# Example: calculating variance and standard deviation of the monthly revenues
variance = sum((r - average_revenue) ** 2 for r in revenues) / len(revenues)
std_deviation = math.sqrt(variance)

# Output with thousands separators (,) and fixed decimal places (.2f)
print("=== Q1 Financial Summary Report ===")
print(f"Total Q1 Revenue:        ${total_revenue:,.2f}")
print(f"Average Monthly Revenue: ${average_revenue:,.2f}")
print(f"Highest Month Revenue:   ${highest_month:,.2f}")
print(f"Lowest Month Revenue:    ${lowest_month:,.2f}")
print(f"Rounded Budget Target:   ${budget_target:,}")
print(f"Revenue Std Deviation:   ${std_deviation:,.2f}")
