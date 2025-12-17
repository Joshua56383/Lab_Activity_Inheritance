class Employee:
    def __init__(self, name):
        self.name = name

class Manager(Employee):
    def manage(self):
        print(f"Manager {self.name} is leading a team.")

class Intern(Employee):
    def learn(self):
        print(f"Intern {self.name} is attending training.")


m = Manager("Robert")
i = Intern("James")
m.manage()
i.learn()