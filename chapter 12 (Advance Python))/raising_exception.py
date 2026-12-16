a = int(input("Enter a : "))
b = int(input("Enter b : "))

if(b == 0):
    raise ZeroDivisionError("program is not meant to divide number by zero")
else:
    print(f"The division a/b is {a/b}")