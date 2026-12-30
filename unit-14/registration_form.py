# registration_form.py
# Collect user details, clean text fields with method chaining,
# and display a formatted registration summary.

# Collect details and clean text fields using method chaining
full_name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
email = input("Enter your email address: ").strip().lower()
age = int(input("Enter your age: ").strip())
gpa = float(input("Enter your GPA: ").strip())

# Display the formatted registration summary
print("\n=== Registration Summary ===")
print(f"Full Name: {full_name}")
print(f"Country:   {country}")
print(f"Email:     {email}")
print(f"Age:       {age}")
print(f"GPA:       {gpa:.2f}")
print("=" * 28)
