'''
17. Format the following using f-strings:
Display a price $19.99 with exactly 2 decimal places
Show a percentage 0.857 as 85.7%
Display your name in a 20-character field, right-aligned
'''
price = 19.99
percentage = 0.857
name = "rita"

# 1. Display a price $19.99 with exactly 2 decimal places
print(f"Price: ${price:.2f}")

# 2. Show a percentage 0.857 as 85.7%
print(f"Percentage: {percentage:.1%}")

# 3. Display your name in a 20-character field, right-aligned
print(f"Name: {name:>20}")
