# Que 1
a = input("Enter name : ")
print(f"Good Afternoon {a} ")

# Que 2
letter = '''Dear <|Name|> ,
            You are selected!
            <|Date|>'''

print(letter.replace("<|Name|>" , "Yash").replace("<|Date|>" , "1 JAN 2027"))

# Que 3
string = "ya  sh"
print(string.find("  ")) # 2