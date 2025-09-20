'''
20. Write a program that asks for a temperature in Fahrenheit and converts it to Celsius, displaying the
result with 1 decimal place.
'''
if __name__ == "__main__":
    # Ask user for input
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))

    # Convert to Celsius
    celsius = (fahrenheit - 32) * 5 / 9

    # Display with 1 decimal place
    print(f"Temperature in Celsius: {celsius:.1f}")