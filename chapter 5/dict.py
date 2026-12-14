# Dictionary is mutable
marks = {
    "harry" : 100,
    "Yash" : 89,
    "Raj" : 12,
}
print(type(marks))  # <class 'dict'>

print(marks)

print(marks["harry"]) #  100

#📍Methods
print(marks.keys()) # dict_keys(['harry', 'Yash', 'Raj'])
print(marks.values()) # dict_values([100, 89, 12])

# 📍Update
marks.update({"harry" : 1})
print(marks)

marks["Sahil"] = 45
print(marks) # {'harry': 1, 'Yash': 89, 'Raj': 12, 'Sahil': 45}

#📍get method (return "None" if key not exist)
print(marks.get("Yash")) # 89

print(marks.items()) # return entire dict
