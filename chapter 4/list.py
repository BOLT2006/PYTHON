# List are mutable 

list = ["apple" , 7 , 45.3 , True , "Rohan"]
print(type(list)) # class <list>

print(list[0]) # apple

list[0] = "orange"
print(list[0]) # orange

print(list) # ['orange', 7, 45.3, True, 'Rohan']

# Methods

list_2 = [1,8,7,2,21,15]

# 1. Insertion at the End
list.append("Yash")
print(list)

# 2. sort
list_2.sort() #[1, 2, 7, 8, 15, 21]
print(list_2)

# 3. reverse
list_2.reverse() # [21, 15, 8, 7, 2, 1]
print(list_2)

# 4. insert
list_2.insert(3 , "Yash")
print(list_2)

# 5. pop
list_2.pop(3)
print(list_2)

# 6. remove
list_2.remove(21)
print(list_2)
