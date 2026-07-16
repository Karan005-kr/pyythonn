# 1. Write a program using functions to find greatest of three numbers.

def greatest(a, b, c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    else:
        return c


a = int(input("enter your number: "))
b = int(input("enter your number: "))
c = int(input("enter your number: "))

print(greatest(a, b, c))