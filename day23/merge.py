'''
17. List operations 
Write a function that merges two lists into one and removes duplicates.
'''
def merge_unique(lst1, lst2):
    return list(set(lst1 +lst2)) 

if __name__ == "__main__":
    #example
    print (merge_unique([1, 2, 3, 3, 2,2],[4, 5]))