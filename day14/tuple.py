'''
5. Tuples – Basic Understanding
○ Create a tuple with values (10, 20, 30, 40).
○ Try changing the second value to 25. What happens? Why?
○ Convert the tuple into a list, change the second value, and convert it back into
a tuple.
'''

if __name__ == "__main__":
    # create tuples
    numbers = (10 , 20, 30, 40)
    numbers_list  = list(numbers)
    numbers_list[1] = 25
    numbers_tuple = tuple(numbers_list)
    print (numbers)
    print (numbers_list)
    print (numbers_tuple)

 





 