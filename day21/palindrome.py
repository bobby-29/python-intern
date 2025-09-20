'''
Palindrome check 
Write a function is_palindrome(word) that checks if a word is a palindrome (same 
forwards and backwards). 
Example: 
is_palindrome("madam") → True   
is_palindrome("python") → False
'''
def is_palindrome(word):
    return word == word[::-1] #compare word with its reverse
#Examples
print(is_palindrome("madam")) #True
print(is_palindrome("python")) #false