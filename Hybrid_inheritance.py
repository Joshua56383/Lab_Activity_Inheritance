class Salary:
    def __init__(self, pay): self.pay = pay

class Skills:
    def __init__(self, tech): self.tech = tech

class Developer(Salary, Skills):
    def __init__(self, pay, tech):
        Salary.__init__(self, pay)
        Skills.__init__(self, tech)
    def dev_info(self): print(f"Pay: {self.pay} | Tech: {self.tech}")

class Project:
    def __init__(self, proj): self.proj = proj

class TechLead(Developer, Project):
    def __init__(self, pay, tech, proj, size):
        super().__init__(pay, tech)
        Project.__init__(self, proj)
        self.size = size
    def lead(self): print(f"Leading {self.size} on {self.proj} with {self.tech}")

tl = TechLead(150000, "Python", "AI Project", 10)
tl.dev_info()
tl.lead()