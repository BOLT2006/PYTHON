class Employee:
    company = "ITC"
    name = "Default name"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")
        
class Coder:
    language = "Python"
    def printLanguage(self):
        print(f"Out of all the languages here is your language : {self.language}")

# ⭐ Multiple Inheritance
class Programmer(Employee , Coder):
    company = "ITC Infotech"
    def showLanguage(self):
         print(f"The name is {self.company} and he is good in {self.language} language")

a = Employee()
b = Programmer()


# 📍 Using One class
b.show()
b.printLanguage()
b.showLanguage()