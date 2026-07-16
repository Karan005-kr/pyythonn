class Student:
    def __init__(self , marks , name):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your avg score is :", sum/3)

s1 = Student("tony stark", [99, 98, 96])
s1.get_avg()