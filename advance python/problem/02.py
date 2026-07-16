# 2. Write a program to print third, fifth and seventh element from a list using enumerate
# function.
l = [2, 3, 1, 31, 341, 121, 12]

for i , item in enumerate(l):
    if i == 2 or i==4 or i == 6:
        print(item)