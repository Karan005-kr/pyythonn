class employee:
    language = "py"              #This is class attribute
    salary = 12000000

Karan = employee()
Karan.language = "Javascript"              #This is instance attribute
print(Karan.salary , Karan.language)

# note: instance attributes , takes preference over class attributes during assignment and retrievat