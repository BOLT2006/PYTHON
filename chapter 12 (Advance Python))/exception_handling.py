try :
    a = int(input("Enter a number : "))
    print(a)

except ValueError as e:
    print("Err : Enter valid number")
    
except Exception as e:
    print(e)
    
print("Thank you")