# ⭐ Reading the content
with open("donkey.txt" , "r") as f:
    content = f.read()
    
   
content =  content.replace("Donkey","####")
      
# ⭐ Writing the content
with open("donkey.txt" , "w") as f:
    f.write(content) 