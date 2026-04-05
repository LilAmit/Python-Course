import turtle
import random

screen = turtle.Screen()
screen.title("Catch the mouse! ")
screen.bgcolor("lightyellow")

player = turtle.Turtle()
player.shape("turtle")
player.penup()

target = turtle.Turtle()
target.shape("circle")
target.color("red")
target.penup()

def MoveToRandomPosition():
    x = random.randint(-200, 200)
    y = random.randint(-200, 200)
    target.goto(x, y)



score = 0

colors = ["red", "green", "orange", "purple", "black"]

msg = turtle.Turtle()
msg.hideturtle()
msg.penup()
msg.goto(-300, 260)

def update_score():
    msg.clear()
    msg.write(f"score: {score}", align="right", font=("Arial", 16, "bold"))

def clicked(x, y):
    target.goto(x, y)


def move_up():
    player.setheading(90)
    player.forward(30)
    player.color(random.choice(colors))
    check_hit()

def move_down():
    player.setheading(270)
    player.forward(30)
    player.color(random.choice(colors))
    check_hit()

def move_left():
    player.setheading(180)
    player.forward(30)
    player.color(random.choice(colors))
    check_hit()

def move_right():
    player.setheading(0)
    player.forward(30)
    player.color(random.choice(colors))
    check_hit()


def check_hit():
    global score
    if player.distance(target) < 20:
        score += 1
        update_score()
        MoveToRandomPosition()

MoveToRandomPosition()

screen.onclick(clicked)
screen.listen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right") 

update_score()
screen.mainloop()