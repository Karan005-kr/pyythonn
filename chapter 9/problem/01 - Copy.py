# 1. Write a program to read the text from a given file ‘poems.txt’ and find out
# whether it contains the word ‘twinkle’.


f = open("poem.txt")
data = f.read()

if("twinkle" in data):
    print("The word is present")

else:
    print("the word is not present")

f.close()