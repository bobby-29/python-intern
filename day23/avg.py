'''
13. Using sum() 
Write a function average(numbers) that calculates the average of a list of 
numbers using sum() and len().
'''
def average(numbers):
    return sum(numbers) / len(numbers)
if __name__ == "__main__":
# Example
 nums = [10, 20, 30, 40]
print(average(nums))  # Output: 25.0