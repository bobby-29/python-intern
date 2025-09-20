'''
16. Create a program that takes a sentence and displays:
The length of the sentence
The sentence in reverse
Each word on a separate line
The sentence with each word capitalized
'''
# Program to process a sentence

# take input
sentence = input("Enter a sentence: ")

# 1. Length of the sentence
print("Length of the sentence:", len(sentence))

# 2. Sentence in reverse
print("Reversed sentence:", sentence[::-1])

# 3. Each word on a separate line
print("Words in the sentence:")
for word in sentence.split():
    print(word)

# 4. Sentence with each word capitalized
print("Capitalized sentence:", sentence.title())
if __name__ == "__main__":
    print("Reversed sentence:", sentence)