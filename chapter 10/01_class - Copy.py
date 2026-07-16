class employee:
    language = "py"              #This is class attribute
    salary = 12000000

Karan = employee()
Karan.name = "Karan"              #This is instance attribute
print(Karan.name , Karan.salary , Karan.language)

cherry = employee()
cherry.name = "cherry"
print(cherry.name , cherry.salary , cherry.language)


# here name is object attribute and salary and language are class attributes as they directly belong to the class