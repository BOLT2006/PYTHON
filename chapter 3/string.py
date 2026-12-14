name = "Yash"
name_2 = "Harry"
print(name[3]) # h
print(name[0 : 3]) # Yas (last index is not included)

#Negative Slicing
print(name_2[-4 : -1]) # arr
print(name_2[1 : 4]) # arr

# Different case
print(name_2[:4]) # Harr

# Skip Value [start : end : skip]
name_3 = "amazing"
print(name_3[1 : 4])
print(name_3[1 : 4 : 2])

name_4 = "abcdefghijklmnopqrstuvwxyz"
print(name_4[0 : 9 : 4])