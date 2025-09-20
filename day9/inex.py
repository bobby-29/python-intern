'''
24. Word Statistics: Create a program that asks for a sentence and displays:
Number of characters (including spaces)
Number of characters (excluding spaces)
Number of words
Longest word in the sentence
'''
# word statistics program

# Ask for a sentence
sentence = input("E nter a sentence:")
# Number of characters (including space)
chars_including_space = len(sentence)

# Number of character (excluding space)
chars_excluding_space = len(sentence.replace("",""))
# Number of words
word = sentence.split()
num_word = len(word)

# longest word
longest_word = max(word, key=len)

# Display results
print("\n--- word ststistics ---")
print("Number of character(including space):",chars_including_space)
print("Number of character (excluding spsce):",chars_excluding_space)
print("Number of words:", num_word)
print("Longest word:",longest_word)


