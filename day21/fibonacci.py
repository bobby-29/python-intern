'''
10. Recursive Fibonacci 
Write a function fibonacci(n) that returns the n-th Fibonacci number using 
recursion. 
Example: 
fibonacci(6)   
# Output: 8
'''

def fibonacci(n):
    if n<= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1 ) + fibonacci(n-2)
    
if __name__ =="__main__":
    print(fibonacci(6)) 