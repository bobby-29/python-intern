'''
Tuple unpacking 
Write a function that takes a tuple (name, age, city) and prints it in a formatted way: 
Name: Alice, Age: 25, City: London 
'''
def print_person(info):
    name, age, city = info
    print(f"Name: {name}, Age:{age}, City:{city}")

if __name__ == "__main__":
    #example
    print_person(("Alice", 25, "london"))
    