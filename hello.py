# Import date class from datetime module to get today's date
from datetime import date

# Ask the user to enter their name
name = input("Enter your name: ")

# Ask the user to enter their internship role
role = input("Enter your internship role: ")

# Get today's date
today = date.today()

# Display the collected information
print("\n--- Internship Details ---")
print("Name:", name)
print("Role:", role)
print("Date:", today)
