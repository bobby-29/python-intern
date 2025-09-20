'''
23. Word frequency counter 
Write a function count_words(text) that returns a dictionary with each word and its 
frequency. 
Example: 
count_words("apple banana apple")   
# Output: {'apple': 2, 'banana': 1)
'''
def count_words(text):
    words = text.split()  # split text into words
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq

if __name__ == "__main__":
# Example usage
 print(count_words("apple banana apple"))