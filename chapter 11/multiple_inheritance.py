class Employee:
    company = "ITC"
    def show(self):
        print(f"The name is {self.company} and the company is {self.company}")

class Coder:
    language = "python"
    def printLanguage(self):
        print(f"Out of all the language here is your language : {self.language}")

class Programmer(Employee):
    company = "ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.Language} langauge")

a = Employee()
b = Programmer()

b.show()
b.showLanguage()
b.printLanguages()