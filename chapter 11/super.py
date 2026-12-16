class Employee:
    def __init__(self):
        print("Constructor Of Employee")
    a = 1

class Programmer(Employee):
    def __init__(self):
            print("Constructor Of Programmer")
    b = 2

class Manager(Programmer):
    def __init__(self):
            super().__init__()
            print("Constructor Of Manager")
    c = 3


# obj1 = Employee()

# print(obj1.a) # Constructor Of Employee and 1

# obj2 = Programmer()
# print(obj2.b) #Constructor Of Programmer and 2

obj3 = Manager()
print(obj3.c)
