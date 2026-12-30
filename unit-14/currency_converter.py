# currency_converter.py
# Convert a USD amount into two other currencies using exchange-rate variables,
# formatted with thousands separators and two decimal places.

# Collect the amount from the user as a float
amount_usd = float(input("Enter the amount in USD: "))

# Approximate exchange-rate variables (1 USD to target currency)
usd_to_eur = 0.92
usd_to_gbp = 0.79

# Calculate converted amounts
amount_eur = amount_usd * usd_to_eur
amount_gbp = amount_usd * usd_to_gbp

# Display results with thousands separators (,) and two decimal places (.2f)
print(f"\nOriginal Amount (USD): ${amount_usd:,.2f}")
print(f"Converted to EUR:      €{amount_eur:,.2f}")
print(f"Converted to GBP:      £{amount_gbp:,.2f}")
