'''
7. Default arguments in a function 
Write a function power(base, exponent=2) that returns base ** exponent. 
Call it with one argument and with two arguments. 
'''

# function with default argument
def power(base, exponent=2):
    return base ** exponent  # returns base raised to the power of exponent

# calling with one argument
print(power(5))     # 25 (5^2, because default exponent=2)

# calling with two arguments
print(power(5, 3))  # 125 (5^3)