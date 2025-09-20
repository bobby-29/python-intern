'''
15. List basics 
Write a function get_first_last(lst) that takes a list and returns a tuple 
containing the first and last element.
'''
def get_first_last(lst):
    return (lst[0], lst[-1])

if __name__ == "__main__":
#Example
 print(get_first_last([10, 20, 30, 40]))