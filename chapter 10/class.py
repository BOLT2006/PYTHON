class Employee:
    # name = "Yash"
    language = "Python" # ⭐ Class Attribute
    salary = 12000000
    

# 📍Object
yash = Employee()  # yash is a object              
# print(yash.name , yash.language ) # Yash 12000000

rohan = Employee()
rohan.name = "Rohan Arora" # ⭐ instance attribute
print(rohan.name , rohan.salary , rohan.language)