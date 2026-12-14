# 📍 Function
# def avg():
#     a = int(input("Enter a : "))        
#     b = int(input("Enter b : "))        
#     c = int(input("Enter c : ")) 
    
#     average = (a + b + c) / 3
    
#     print("Average : " , average)        
# avg()

#📍 Function with Argument

# def goodDay(name , ending) :
#     print(f"Good Day {name}")
#     print(ending)
    
# goodDay("Yash" , "thank you !")

# 📍 Function with return
def avg():
      a = int(input("Enter a : "))        
      b = int(input("Enter b : "))        
      c = int(input("Enter c : ")) 
        
      average = (a + b + c) / 3
        
      print("Average : " , average)
      return average
  
a = avg()
print(a)