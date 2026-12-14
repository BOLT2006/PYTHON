# Set doesnt repeat element
s = {1,3,4,5 , 5 , "yash"}
print(type(s))  # <class 'set'>
print(s) # {1, 3, 4, 5}

# 📍Empty set
e = set() # Dont use s = {} as it will create empty dictionary

# 📍Methods

# 1.Add
s.add(11)
print(s)

# 2. Remove
s.remove(11)
print(s)

# 3.Update
s.update(["yash" , 3])
print(s)

# 2.Clear
s.clear()
print(s)