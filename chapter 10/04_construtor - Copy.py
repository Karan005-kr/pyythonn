class employee:
    language = "py"              #This is class attribute
    salary = 12000000

    def __init__(self, name, salary, langauge):

        self.name = name 
        self.salary = salary
        self.language = langauge
        print("I am creating object") #DONOR METHOD WHICH IS AUTOMATICALLY CALL

    def getInfo(self):
        print(f"The Language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")

Karan = employee("karan", 1300000 , "javascript")
print(Karan.name , Karan.salary, Karan.language)