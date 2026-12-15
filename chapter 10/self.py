class Employee:
    language = "c++" # class attr
    name = "Rahul"
    
    # ⭐ self
    def getinfo(self):
        print(f"The name is {self.name}")
        
    def greet(self):
        print("Good Morning")

yash = Employee()
yash.language = "python"  # instance attr

print(yash.language)  # python ⭐(class attr > instance attr )
yash.getinfo()
yash.greet()