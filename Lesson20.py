import turtle
import random

# screen setup
screen = turtle.Screen()
screen.setup(width=800, height=400)
screen.title("Turtle Race")

# finish line position
finish_line = 350

# colors for turtles
colors = ['red', 'blue', 'green', 'orange']

# create turtles
red_turtle = turtle.Turtle(shape='turtle')
red_turtle.color('red')
red_turtle.penup()
red_turtle.goto(-350, -100)

blue_turtle = turtle.Turtle(shape='turtle')
blue_turtle.color('blue')
blue_turtle.penup()
blue_turtle.goto(-350, -30)

green_turtle = turtle.Turtle(shape='turtle')
green_turtle.color('green')
green_turtle.penup()
green_turtle.goto(-350, 40)

orange_turtle = turtle.Turtle(shape='turtle')
orange_turtle.color('orange')
orange_turtle.penup()
orange_turtle.goto(-350, 110)


turtles = [red_turtle, blue_turtle, green_turtle, orange_turtle]


# draw the finish line
EndLine = turtle.Turtle()
EndLine.hideturtle()
EndLine.penup()
EndLine.goto(finish_line, -150)
EndLine.pendown()
EndLine.left(90)
EndLine.forward(300)

# variable to track winner
winner_declared = False

# turtle for writing the winner message
message = turtle.Turtle()
message.hideturtle()
message.penup()

# function to move turtles one step on each click
def move_turtles(x, y):
    global winner_declared
    if winner_declared:
        return  # Stop if winner already announced

    for t in turtles:
        t.forward(random.randint(1, 10))
        if t.xcor() >= finish_line and not winner_declared:
            winner_declared = True
            winner_color = t.pencolor()
            message.goto(0, 0)
            message.write(f"{winner_color.capitalize()} turtle wins!", align="center", font=("Arial", 24, "bold"))

# bind left mouse click to move_turtles function
screen.onclick(move_turtles)

screen.mainloop()
