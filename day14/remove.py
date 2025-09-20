'''
8. Sets – Remove Duplicates
Write a Python program to remove duplicates from the list:
nums = [1, 2, 2, 3, 4, 4, 5]
○ Expected output: [1, 2, 3, 4, 5] (order doesn’t matter)
'''
# Remove a duplicate
nums = [ 1, 2 , 2, 3, 4, 4, 5]
remove_dup = set(nums)
print(nums)
print(remove_dup)
