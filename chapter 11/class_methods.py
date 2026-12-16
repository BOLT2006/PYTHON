class EMployee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The class value of a is {cls.a}")
        
e = EMployee()
e.a = 45

# ⭐ Before using @classmethod
# e.show() #45

# ⭐ After using @classmethod
e.show() #1
