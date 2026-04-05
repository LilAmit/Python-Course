def CalculateArea(height, width):
    area = height * width
    return area

area = CalculateArea(10, 5)
print(area)

if 9 == 1:
    print("are you stupid?")
else:
    print("no shit")

import turtle 
#t = turtle.Turtle()

#s = int(input("side of the sqaure: "))

#col = input("color name or hex value of color (#RRGGBB): ")

#t.fillcolor("green")

#t.begin_fill


# drawing the sqaure side of side s
#for i in range(4):
#    t.forward(200)
#    t.right(90)

#t.end_fill()

#t2 = turtle.Turtle()
#t2.speed(10)

#t2.fillcolor("blue")
#t2.begin_fill()

# drawing the sqaure of side s

#for i in range(4):
#    t2.forward(200)
#    t2.left(90)

# turtle.mainloop()

#t = turtle.Turtle()
#t.speed(0)
#length = 10
#for i in range (30): #while(true):
#    t.forward(length)
#    t.right(90)
#    length += 10 # Increasing the length of the rib each round

#turtle.done()
#t = turtle.Turtle()
#def DrawStar(size):
#    for _ in range(5):
#       t.pendown()
#        t.forward(size)
#        t.right(144)
#        t.penup()

#DrawStar(60)
#turtle.done()  


#def DrawHexagon(size):
#    for _ in range(6):
#        turtle.forward(size)
#        turtle.right(60)

#DrawHexagon(80)

#def DrawTriangle(size):
#    for _ in range(3):
#       turtle.forward(size)
#       turtle.right(120)

#def DrawStarOfDavid(size):
#    DrawTriangle(size)
#   turtle.right(180)
#    turtle.penup()
#    turtle.forward(size / 3)
#   turtle.pendown()
#    turtle.left(60)
#    DrawTriangle(size)

#DrawStarOfDavid(150)

t = turtle.Turtle()
t.speed(9)
t.shape("circle")
t.penup()

colors = ["red", "blue", "green", "orange", "purple"]

for i in range(36):
    #changing colors every level
    t.color(colors[ i % len(colors)])
    #The ring seals
    t.stamp()
    #A small turn to create a circular pattern
    t.forward(20)
    t.right(10)

turtle.done