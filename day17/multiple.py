'''
Task 3: Multiple Exception Types Create a user registration system that validates:
● Email format (raise ValueError for invalid emails)
● Age range (custom InvalidAgeError for ages outside 13-120)
● Password strength (custom WeakPasswordError)
● Handle TypeError for wrong data types
● Use multiple except blocks and else/finally clauses
'''
# if __name__=="__main__":
import re

# Custom exceptions
class InvalidAgeError(Exception):
    pass

class WeakPasswordError(Exception):
    pass

try:
    # User input
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    age = input("Enter your age: ")
    password = input("Enter your password: ")

    # Type validation
    if not isinstance(name, str) or not isinstance(email, str) or not age.isdigit() or not isinstance(password, str):
        raise TypeError("Invalid data type entered")

    age = int(age)

    # Email validation
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        raise ValueError("Invalid email format")

    # Age validation
    if age < 13 or age > 120:
        raise InvalidAgeError("Age must be between 13 and 120")

    # Password strength validation
    if len(password) < 6 or password.isalpha() or password.isdigit():
        raise WeakPasswordError("Password too weak. Use mix of letters and numbers, min 6 chars")

except ValueError as ve:
    print("Error:", ve)

except InvalidAgeError as iae:
    print("Error:", iae)

except WeakPasswordError as wpe:
    print("Error:", wpe)

except TypeError as te:
    print("Error:", te)

else:
    print("Registration successful!")
    print("Name:", name)
    print("Email:", email)
    print("Age:", age)

finally:
    print("Registration process ended.")