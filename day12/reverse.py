'''
2. Lists – Problem Solving
○ Given a list of numbers [10, 20, 30, 40, 50], write a Python program
to:
■ Replace the second element with 25.
■ Reverse the list without using .reverse() method
'''

# if__name__ == "__main__":
# list of number
numbers=[10,20,30,40,50]
# Replace the second element (index1) with 25
numbers [1] = 25
# Reverse the list without using .reverse()
reversed_list = numbers[::-1]
print("number list:", numbers)
print("Reversed list:", reversed_list)
