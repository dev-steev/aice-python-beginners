# distribution.py
# Simulating even distribution of items among groups using // and %

# Scenario: Distributing apples evenly among gift baskets
total_items = 53
number_of_groups = 6

# Calculate complete shares and leftovers
items_per_group = total_items // number_of_groups
leftover_items = total_items % number_of_groups

print(f"Total items to distribute: {total_items}")
print(f"Number of groups: {number_of_groups}")
print(f"Complete share per group (//): {items_per_group}")
print(f"Leftover items (%): {leftover_items}")

# Determine whether a number is even or odd using % 2 == 0
if total_items % 2 == 0:
    print(f"{total_items} is even.")
else:
    print(f"{total_items} is odd.")

if leftover_items % 2 == 0:
    print(f"Leftover count ({leftover_items}) is even.")
else:
    print(f"Leftover count ({leftover_items}) is odd.")
