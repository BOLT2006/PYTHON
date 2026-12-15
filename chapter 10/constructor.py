class Employee:
    language = "python"
    salary = 1200000
    
    # ⭐ dunder method (automatically called)
    def __init__(self , name , salary , language):
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")
    
    def getinfo():
        print(f"The Language is {self.language}.The salary is {self.salary}")
        
        
yash = Employee("Yash" , 123456 , "C")
# yash.name = "Yash"
print(yash.name , yash.salary , yash.language)