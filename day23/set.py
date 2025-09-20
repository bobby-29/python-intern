'''
20. Set basics 
Write a function that takes two sets and returns their intersection, union, and 
difference. 
'''
def sets_operation(a, b):
    return (a & b, a | b, a - b)


# Example usage
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
result = sets_operation(set1,set2)
print ("intersectio:", result[0])
print ("union:", result[1])
print ("difference:", result[2])


