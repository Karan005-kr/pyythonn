# 4. Add a static method in problem 2, to greet the user with hello

class calculator:

    @staticmethod
    def greet():
        print("Good morning")

    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"the square is {self.n*self.n}")

    def cube(self):
        print(f"the cube is {self.n*self.n*self.n}")

    def squareroot(self):
        print(f"the squareroot is {self.n**1/2}")


a = calculator(4)
a.square()
a.cube()      
a.squareroot()
a.greet()        