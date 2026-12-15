f = open("poem.txt")
data = f.read()
if data.find("twinkle") :
    print("The poem contain twinkle word")
else:
    print("The poem didn't contain the twinkle word")