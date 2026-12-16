try :
    a = int(input("Enter a number : "))
    print(a)
    
except Exception as e:
    print(e)

# 🌟 if try block successfully executed it goes inside the else block    
else:
    print("I am inside else")
# 🌟 It is always executed
finally :
    print("It is always executed")