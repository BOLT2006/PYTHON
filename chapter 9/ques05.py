words = ["Donkey" , "animal" , "funny"]
# ⭐ Reading the content
with open("donkey.txt" , "r") as f:
    content = f.read()
    
for word in words:
    content =  content.replace(word,"#" * len(word))
      
# ⭐ Writing the content
with open("donkey.txt" , "w") as f:
    f.write(content) 