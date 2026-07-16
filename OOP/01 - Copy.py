class Student:

    #default constructors
    def __init__(self):
        pass


    # Parameterized constructors
    def __init__(self, fullname, marks):
        self.name  = fullname
        self.marks = marks
        print("adding new atudent in database")

    def welcome(self):
        print("welcome student", self.name)

    def get_marks(self):
        return self.marks

s1 = Student("karan" , 98)
s1.welcome()
print(s1.get_marks())