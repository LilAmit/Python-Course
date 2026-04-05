#banana = "a, b, c, d, e"

#list = ["a", "b", "c", "d", "e"]

#NumList = [0, 1, 2, 3, 4, 5, 6, 7, 8]

#IsInList = 3 in NumList

#for num in NumList:
#    print(num, end= " ")

#while 1 in NumList:
#    NumList.remove(1)

#print()

#i = 0

#while i < len(NumList):
#    print(NumList[i])
#    i = i + 1


#1 
students = ["Arina", "Amit", "Ron", "Roy", "Eli"]

for name in students:
    print(name)

#2
numbers = list(range(1, 21))

for num in numbers:
    if num % 2 != 0:
        print(num)

#3
numbers = []

for i in range(5):
    num = int(input("Enter an int: "))
    numbers.append(num)

total = sum(numbers)
average = total / len(numbers)

print("Sum:", total)
print("Average:", average)

#4
animals = ["dog", "cat", "lion", "elephant", "tiger"]

index = len(animals) - 1

while i >= 0:
    print(animals[i])
    i -= 1

#5
colors = ["red", "blue", "green", "yellow", "purple"]

if "blue" in colors:
    print("The color blue is in the list")
else:
    print("The color blue is not in the list")

if "yellow" in colors:
    print("The color yellow is in the list")
else:
    print("The color yellow is not in the list")

#6
words = ["apple", "banana", "cherry", "date", "elderberry"]

print("Length of list:", len(words))
print("First item:", words[0])
print("Last item:", words[-1])

#7
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print("First 3 numbers:", numbers[:3])
print("Last 3 numbers:", numbers[-3:])

#8
import random

numbers = [random.randint(1, 100) for _ in range(7)]

print("Numbers:", numbers)
print("Maximum number:", max(numbers))
print("Minimum number:", min(numbers))

numbers.sort()
print("Sorted numbers:", numbers)
