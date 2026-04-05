import turtle

#1 creating a window
#wn = turtle.Screen() #creating a window
#wn.setup(width=500, height=300) #setting the size of the window

#2 creating a turtle and editing it
#t = turtle.Turtle() #creating a turtle
#t.shape("turtle") #setting the shape of the turtle
#t.color("blue") #setting the color of the turtle
#t.penup() #lifting the pen so it doesn't draw


#3 define a function that will be called when pressing right arrow
#def MoveRight():
#    t.setheading(0)  # set heading to the right (0 degrees)
#    t.forward(20)  # move forward by 20 units

#4 binding the function to the right arrow key
#t.onkey(MoveRight, "Right") 

#5 listen for key presses
#wn.listen()  

# keep the window open
#t.mainloop()  


wn = turtle.Screen()  
wn.setup(width=500, height=300)
turtle.shape("turtle")
turtle.penup()

#Limits
LIMIT_X = 250
LIMIT_Y = 150
STEP = 20

def MoveRight():
    if turtle.xcor() + STEP <= LIMIT_X:
        turtle.setheading(0)
        turtle.forward(STEP)

def MoveLeft():
    if turtle.xcor() - STEP >= -LIMIT_X:
        turtle.setheading(180)
        turtle.forward(STEP)

def MoveUp():
    if turtle.ycor() + STEP <= LIMIT_Y:
        turtle.setheading(90)
        turtle.forward(STEP)

def MoveDown():
    if turtle.ycor() - STEP >= -LIMIT_Y:
        turtle.setheading(270)
        turtle.forward(STEP)

# Binding the functions to the arrow keys

turtle.onkey(MoveRight, "Right")
turtle.onkey(MoveLeft, "Left")
turtle.onkey(MoveUp, "Up")
turtle.onkey(MoveDown, "Down")

wn.listen()  
turtle.mainloop()