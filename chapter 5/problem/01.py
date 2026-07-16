# 1. Write a program to create a dictionary of Hindi words with values as their English
# translation. Provide user with an option to look it up!

words = {
    "madad": "help",
    "kursi": "chair",
    "pustak": "book",
}
word = input("Enter a Hindi word to look up its English translation: ")

print(words[word])