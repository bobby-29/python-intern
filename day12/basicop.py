'''
1. Lists – Basic Operations
○ Create a list of numbers from 1 to 10.
○ Access the 3rd and last element.
○ Add 11 at the end and remove the number 5.
    '''


if __name__== "__main__":

    # Create a list of numbers from 1 to 10
    # 1, n-1
    numbers = list(range(1, 11))  
    print("Original list:", numbers)

    # # Access the 3rd and last element
    # 3rd element , n =1 
    # index = n-1
    third_element = numbers[2]  
    last_element = numbers[-1]
    print("3rd element:", third_element)
    print("Last element:", last_element)

    # # Add 11 at the end
    numbers.append(11)
    print("After adding 11:", numbers)

    # # Remove the number 5
    numbers.remove(5)
    print("After removing 5:", numbers)