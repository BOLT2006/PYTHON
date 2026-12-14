# tuple are immutable
a = (1,2,3,4,5,6 , 5 , 5 , "Yash" , )
print(type(a)) # class <tuple>

# empty tuple
b = () 
print(type(b)) 

# tuple with one element
c = (1,)


# a[0] = "Raj" #❌
# print(a)

# Methods

# 1. count
no = a.count(5)
print(no)

# 2. index
index = a.index("Yash")
print(index)

