class Employee:
    language = "c++" # class attr
    name = "Rahul"
    
    # ⭐ self
    def getinfo(self):
        print(f"The name is {self.name}")
        
    def greet(self):
        print("Good Morning")
    
    # ⭐ static method
    @staticmethod
    def greet2():
        print("Hello There!")

yash = Employee()
yash.language = "python"  # instance attr

print(yash.language)  # python ⭐(class attr > instance attr )
yash.getinfo()
yash.greet()
yash.greet2()