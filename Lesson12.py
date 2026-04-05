#def Greet():
#    print("Hello, welcome to Lesson 12!")

def calculate(x):
     x = 10
     x = 10 * x
     y = x/2
     print(y)

calculate(10)


name = "Tom"

def banana():
    print(name)

def apple():
    print(name)    

banana()

c = 1

def add():
    global c
    c = c + 2
    print(c)

add()

#1
def greet(name):
    print("Hello", name)

greet("Amit")

#2
def AddNumbers(num1, num2):
    result = num1 + num2
    return result

x = AddNumbers(10, 200)
print(x)

#3
def power(base, PowerBy):
    return base ** PowerBy

x2 = power(2, 5)
print(x2)

#4
def multiply(a, b):
    return a * b
result = multiply(5, 10)
print(result)

#5
def CalculateArea(length, width):
    return length * width
area = CalculateArea(5, 3)
print(area)

    