'''
21. Unique elements 
Write a function that removes duplicates from a list by converting it into a set and 
then back to a list. 
'''
def unique_elements(lst):
    return list(set(lst))

if __name__ == "__main__":
#example
 numbers =(1, 2, 3, 4, 5, 6, 7)
print(unique_elements(numbers))
