'''
4. Dictionaries – Word Count
Write a Python program to count how many times each word appears in the list:
words = ["apple", "banana", "apple", "orange", "banana", "apple"]
○
○ Expected output: {"apple": 3, "banana": 2, "orange": 1}
'''

if __name__ == "__main__": 
    # list of word count
    words = ["apple", "banana", "apple", "orange", "banana", "apple"]
    result = {}
    for word in words:
        print(word)
        if word in result:
            result[word] += 1
        else:
            result[word] = 1 
    print(result)
 