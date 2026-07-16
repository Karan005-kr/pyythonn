class employee:
    language = "py"              #This is class attribute
    salary = 12000000

    def getInfo(self):
        print(f"The Language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")

Karan = employee()
Karan.greet()
Karan.getInfo()