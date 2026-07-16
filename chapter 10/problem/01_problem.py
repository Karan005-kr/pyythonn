# 1. Create a class “Programmer” for storing information of few programmers
# working at Microsoft.


class Programmer:
    company = "mircrosoft"
    def __init__(self, name , salary , pin):
        self.name = name
        self.salary = salary
        self.pin = pin


p = Programmer("Karan", 120000, 110040)
print(p.name , p.salary , p.company)

r = Programmer("kirti", 120000, 110040)
print(r.name , r.salary, r.company)
        