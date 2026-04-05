Text = "Hello World"
Alpaca = "mooo"


print(f"alpaca says {Alpaca}")

print(Text[-11])

print("Length is" + str(len(Text)))

Text = Text.upper()
print(Text)

print(Text[0:5])
print(Text[::-1])

# 1
word = "Python"
print(word[::-1])
print(word[3])
print(word[-2])

# 2
str1 = "aaa"
str2 = "bbb"
str3 = 3 * str1 + 2 * str2
print(str3)

name = input("Enter name: ")
for i in name:
    print(i, end= " ")

str = input("Enter a string: ")
count = 1
for letter in str:
    if letter == " ":
        count = count + 1
print(count)        

