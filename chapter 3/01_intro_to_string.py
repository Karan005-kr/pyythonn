# sting slicing

name = "karan"

nameshort = name[0:3]  # start from index 0 all the way till 3 (excluding 3)

print(nameshort)

character1 = name[1]
print(character1)
print(name[0:3])

print(name[:2])

# slicing with skip value

word = "abcdefghij"
print(word[0:10:2])  # start : end : skip value