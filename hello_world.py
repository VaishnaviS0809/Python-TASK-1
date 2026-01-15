# This program prints user details and current date

# Importing date module
from datetime import date

# Taking user input
name = input("Enter your name: ")
role = input("Enter your internship role: ")

# Storing today's date
today_date = date.today()

# Printing output
print("\n--- Internship Details ---")
print("Name:", name)
print("Role:", role)
print("Date:", today_date)
