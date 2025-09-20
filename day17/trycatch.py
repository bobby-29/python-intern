'''
Task 1: Basic Try-Catch Implementation Create a simple calculator that handles division by
zero and invalid input errors. The program should:
● Take two numbers as input
● Perform basic operations (+, -, *, /)
● Handle ZeroDivisionError and ValueError
● Continue running until user chooses to exit
'''
# if__name__=="__main__":
while True:
    # Get user input
    num1 = input("Enter the first number: ")
    if num1 == "exit":
        break
    num2 = input("Enter the second number: ")
    operation = input("Enter operation (+, -, *, /): ")

    # Try to convert inputs to floats and handle errors
    try:
        num1 = float(num1)
        num2 = float(num2)

        # Perform the operation
        if operation == "+":
            print(f"Result: {num1 + num2}")
        elif operation == "-":
            print(f"Result: {num1 - num2}")
        elif operation == "*":
            print(f"Result: {num1 * num2}")
        elif operation == "/":
            if num2 != 0:
                print(f"Result: {num1 / num2}")
            else:
                print("Error: Cannot divide by zero.")
        else:
            print("Invalid operation.")
    except ValueError:
        print("Invalid number input. Please enter a valid number.")