# 2. Write a python program using function to convert Celsius to Fahrenheit.

def convert(c):
    return (9/5) * c + 32

c = float(input("Enter temperature in Celsius: "))
f = convert(c)
print("Temperature in Fahrenheit:", round(f, 2))
