
import turtle
import random
import time

screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor("black")
screen.title("משחק הנחש")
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

# שליטת חיצים
def go_up():
    if snake.direction != "down":
        snake.direction = "up"

def go_down():
    if snake.direction != "up":
        snake.direction = "down"

def go_left():
    if snake.direction != "right":
        snake.direction = "left"

def go_right():
    if snake.direction != "left":
        snake.direction = "right"

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

score_display = turtle.Turtle()
score_display.hideturtle()
score_display.color("white")
score_display.penup()
score_display.goto(-370, 350)

# טיימר
timer_display = turtle.Turtle()
timer_display.hideturtle()
timer_display.color("yellow")
timer_display.penup()
timer_display.goto(250, 350)

def near(t1, t2):
    return t1.distance(t2) < 20

def grow():
    segment = turtle.Turtle()
    segment.shape("square")
    segment.color("lightgreen")
    segment.penup()
    segments.append(segment)


def reset_game():
    global segments, score, time_left, high_score, reason

    if score > high_score:
        high_score = score

    # הצגת הודעה בהתאם לסיבה
    if reason == "body":
        print("הפסדת - פגעת בעצמך!")
    else:
        print("המשחק נגמר - הזמן תם")

    # איפוס
    snake.goto(0, 0)
    snake.direction = "stop"
    for s in segments:
        s.hideturtle()
    segments.clear()
    score = 0
    time_left = GAME_TIME
    reason = "timeout"
    game_loop()


def game_loop():
    global score, time_left, reason
    start_time = time.time()

    while time_left > 0:
        screen.update()
        move()

        # תזוזת הגוף
        for i in range(len(segments) - 1, 0, -1):
            x = segments[i - 1].xcor()
            y = segments[i - 1].ycor()
            segments[i].goto(x, y)
        if segments:
            segments[0].goto(snake.xcor(), snake.ycor())

        # אכילת תפוח
        if near(snake, apple):
            apple.goto(random.randint(-350, 350), random.randint(-350, 350))
            grow()
            score += 1

        # פגיעה בעצמי
        for segment in segments:
            if near(snake, segment):
                reason = "body"
                time_left = 0

        # טיימר
        elapsed = time.time() - start_time
        time_left = max(0, int(GAME_TIME - elapsed))
        time.sleep(0.15)

    reset_game()

game_loop()
turtle.done()