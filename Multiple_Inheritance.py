class Salary:
    def __init__(self, amount):
        self.amount = amount

class Skills:
    def __init__(self, tech_stack):
        self.tech_stack = tech_stack

class Developer(Salary, Skills):
    def __init__(self, amount, tech_stack):
        Salary.__init__(self, amount)
        Skills.__init__(self, tech_stack)
    
    def display_dev_info(self):
        print(f"Developer Salary: ${self.amount}, Tech: {self.tech_stack}")


dev = Developer(85000, "Python & Django")
dev.display_dev_info()