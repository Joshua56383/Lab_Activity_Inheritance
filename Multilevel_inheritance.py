class Animal:
    def eat(self):
        print("Eating food...")

class Dog(Animal):
    def bark(self):
        print("Barking...")

class Puppy(Dog):
    def weep(self):
        print("Whining...")


p = Puppy()
p.eat()   
p.bark()  
p.weep()  