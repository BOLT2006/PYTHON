# Que 1
# def greatestAmongThree (a ,  b  , c):
#     if (a > b and a > c):
#         return a
#     elif (b > c and b > a):
#         return b
#     else:
#         return c
    
# print(greatestAmongThree(2,4,5))

# Que 2
# def celsiusToFahrenheit(c):
#     f = (c * 1.8) + 32
#     return f"{f}°C "

# print(celsiusToFahrenheit(20))

# Que 3
# def sumOfnNumber(n):
#     if n == 0:
#         return n 
#     return n + sumOfnNumber(n - 1) 

# print(sumOfnNumber(10))

#Ques 4
def star(n):
    for i in range(n):
        print("*" * (n - i))

star(5)
