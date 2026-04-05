import turtle
#wn = turtle.Screen()
#wn.bgcolor("lightblue")
#wn.setup(width=600, height=400, startx=200, starty=100)
#wn.title("My Turtle Window")

#pen = turtle.Turtle()
#pen.shape("turtle")
#pen.color(100, 200, 130)

#pen.forward(200)
# wn.delay(120)
#pen.right(20)
#pen.forward(200)


#set the colormode to 255
#turtle.colormode(255)
#set color 
#turtle.color(0, 0, 255)

#motion
#for i in range(20):
#    turtle.forward(40+4*i)
#    turtle.right(45)

#t = turtle.Turtle()
#s = int(input("side of the sqaure: "))

#col = input("color name or hex value of the color (#RRGGBB): ")

#t.fillcolor(col)

#t.begin_fill()

#for i in range(4):
#    t.forward(s)
#    t.right(90)

#t.end_fill()

# Create a turtle ogject
pen = turtle.Turtle()

# Set turtle speed and hide turtle
pen.speed(1)
pen.hideturtle()

# Move the turtle to a specific location
pen.penup()
pen.goto(100, 150) #you can change this to any coordinates
pen.pendown()

# Get the current position
current_pos = pen.position()

# Comvert the postion to a string to write it
pos_text = f"Current Position: {current_pos}"

# Write the position on the screen
pen.write(pos_text, font=("Arial", 16, "normal"), align="center")

# Optinal: Mark the position with a dot
pen.dot(8, "blue")

# keep the window open
turtle.done()