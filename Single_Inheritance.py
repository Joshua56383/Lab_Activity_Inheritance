class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Hello, my name is {self.name}.")

class Student(Person):
    def study(self):
        print(f"{self.name} is studying for the exam.")


s = Student("Alice")
s.introduce()  
s.study()      