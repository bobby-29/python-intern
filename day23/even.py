'''
16. List comprehension 
Write a function that takes a list of numbers and returns a new list with squares of 
only the even numbers.
'''
def even_square(lst):
    return [x**2 for x in lst if x % 2 == 0]

#Example
print (even_square([1, 2, 4, 5, 6]))