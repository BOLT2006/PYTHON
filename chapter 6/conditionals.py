a = int(input("Enter your age : "))

# 📍if elif else ladder
if(a >= 18):
    print("You are Allowed to vote")
    print("Good for you")
elif (a <= 0):
    print("Age cannot be 0 or negative")
    print("Please enter a valid age")
else:
    print("You are not allowed to vote")

