'''
5. Find maximum of three numbers 
Write a function find_max(a, b, c) that returns the largest among the three 
numbers. Test it with (5, 12, 9).
'''
# if __name__ == "main":
def find_max(a , b, c):
    if a >= b and a >= c:
        return a # return a 
    elif b >= a and b >= c:
        return b # return b
    else:
        return c # return c
  
# Test
print(find_max(5, 12 , 9))
   