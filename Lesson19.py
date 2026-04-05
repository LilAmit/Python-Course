import turtle 
import random
import time

screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = turtle.Turtle()
snake.shape("square")
snake.color("green")
snake.penup()
snake.speed(0)
snake.direction = "stop"

apple = turtle.Turtle()
apple.shape("circle")
apple.color("red")
apple.penup()
apple.speed(0)
apple.goto(100, 100)

score = 0
high_score = 0
segments = []
GAME_TIME = 30
time_left = GAME_TIME
reason = "timeout"

def move():
    if snake.direction == "up":
        snake.sety(snake.ycor() + 20)
    elif snake.direction == "down":
        snake.sety(snake.ycor() - 20)
    elif snake.direction == "left":        
        snake.setx(snake.xcor() - 20)
    elif snake.direction == "right":    
        snake.setx(snake.xcor() + 20)

# arrows conrtrol
screen.listen()
screen.onkey(lambda: snake.dirction != "down" and snake.setheading(90), "Up")
screen.onkey(lambda: snake.dirction != "up" and snake.setheading(270), "Down")
screen.onkey(lambda: snake.dirction != "right" and snake.setheading(180), "Left")
screen.onkey(lambda: snake.dirction != "left" and snake.setheading(0), "Right")

score_display = turtle.Turtle()
score_display.hideturtle()
score_display.color("white")
score_display.penup()
score_display.goto(-370, 350)

# Timer
timer_display = turtle.Turtle()
timer_display.hideturtle()
timer_display.color("yellow")
timer_display.penup()
timer_display.goto(250, 350)

def game_loop():
    global score, time_left, reason
    start_time = time.time()

    while time_left > 0:
        screen.update()
        move()

        # body movement
        for i in range (len(segments) - 1, 0, -1):
             x = segments[i - 1].xcor()
             y = segments[i - 1].ycor()
            segments[i].goto(x, y)
        if segments:
            segments[0].goto(snake.xcor(), snake.ycor())

        # apple eating
        if near(snake, apple):
            apple.goto(random.randint(-350, 350), random.randint(-350, 350))
            grow()
            score += 1 

        # self hit
        for segment in segments:
            if near(snake, segment):
                reason = "body"
                time_left = 0

        # Timer
        elapsed = time.time() - start_time            
        time_left = max(0, int(GAME_TIME - elapsed))
        time.sleep(0.15)

reset_game()       
        
