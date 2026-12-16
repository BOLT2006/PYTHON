class Employee:
    a = 1
    def display(self):
        print(f"The value of a : {self.a} ")

class Programmer(Employee):
    pass

class Manager(Programmer):
    pass


obj1 = Manager()

obj1.display()