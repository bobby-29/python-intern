'''
4. Even or Odd function 
Write a function is_even(n) that returns True if the number is even, otherwise 
returns False. Use this function in a loop to print whether numbers from 1 to 10 are 
even or odd.
'''
def is_even(n):
    return n % 2 == 0
for i in range(1,11):
    if is_even(i):
        print(i, "is even")
    else:
        print(i, "is odd")
        