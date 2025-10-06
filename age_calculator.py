from datetime import date

print("=== Welcome to the Age Calculator ===")  # Debug: should appear first

try:
    print("Program started...")  # Debug line
    birth_year = int(input("Enter your birth year (e.g., 2005): "))  # should pause here
    current_year = date.today().year
    age = current_year - birth_year
    print(f"You are {age} years old.")
except Exception as e:
    print("Something went wrong:", e)
