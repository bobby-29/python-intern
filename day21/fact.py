'''
Factorial using a function 
Write a function factorial(n) that returns the factorial of a number. 
Example: 
factorial(5)   
# Output: 120 
'''
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Test
print(factorial(5))   # Output: 120