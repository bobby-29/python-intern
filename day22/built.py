'''
12. Using max() and min() 
Write a function that takes a list of numbers and returns the largest and smallest 
number using built-in functions. 
'''
def largest_smallest(numbers):
    largest = max(numbers)
    smallest = min(numbers)
    return largest, smallest

if __name__ == "__main__":
# Example
    nums = [12, 5, 8, 1, 20, 7]
    print(largest_smallest(nums))   # Output: (20, 1)