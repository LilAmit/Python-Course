import turtle
import random
import time

# set up the screen
screen = turtle.Screen()
screen.title("Whack a Mole")
screen.bgcolor("green")
screen.setup(width=600, height=600)

# score highscore and timer
score = 0
highscore = 0
time_left = 60  
game_over_by_bad_mole = False  # check how game ended

# score display
score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.color("white")
score_pen.goto(-250, 260)

# timer display
timer_pen = turtle.Turtle()
timer_pen.hideturtle()
timer_pen.penup()
timer_pen.color("yellow")
timer_pen.goto(200, 260)

# mole turtle
mole = turtle.Turtle()
mole.shape("circle")
mole.color("white")  
mole.shapesize(2, 2)  
mole.penup()
mole.speed(0)

# bad mole turtle 
bad_mole = turtle.Turtle()
bad_mole.shape("circle")
bad_mole.color("red")  # bad mole is red
bad_mole.shapesize(2, 2)  # same size as good mole
bad_mole.penup()
bad_mole.speed(0)

# countdown before game starts
countdown_pen = turtle.Turtle()
countdown_pen.hideturtle()
countdown_pen.penup()
countdown_pen.color("red")
countdown_pen.goto(0, 0)
for i in range(3, 0, -1):
    countdown_pen.clear()
    countdown_pen.write(str(i), align="center", font=("Arial", 48, "bold"))
    screen.update()
    time.sleep(1)
countdown_pen.clear()
countdown_pen.write("Go!", align="center", font=("Arial", 48, "bold"))
screen.update()
time.sleep(1)
countdown_pen.clear()

# update score
def update_score():
    score_pen.clear()
    score_pen.write(f"Score: {score}  Highscore: {highscore}", font=("Arial", 16, "bold"))

# update timer
def update_timer():
    timer_pen.clear()
    timer_pen.write(f"Time: {time_left}", font=("Arial", 16, "bold"))

# move moles randomly
def move_moles():
    if time_left > 0 and not game_over_by_bad_mole:
        # random position for good mole
        x1 = random.randint(-280, 280)
        y1 = random.randint(-280, 240)
        mole.goto(x1, y1)
        
        # random position for bad mole
        x2 = random.randint(-280, 280)
        y2 = random.randint(-280, 240)
        bad_mole.goto(x2, y2)

        screen.ontimer(move_moles, 1000)

# when good mole is pressed
def whack(x, y):
    global score, highscore
    if mole.distance(x, y) < 50:
        score += 1
        if score > highscore:
            highscore = score
        update_score()

# when bad mole is pressed
def hit_bad_mole(x, y):
    global game_over_by_bad_mole
    if bad_mole.distance(x, y) < 50:
        game_over_by_bad_mole = True
        mole.hideturtle()
        bad_mole.hideturtle()
        score_pen.goto(0, 0)
        score_pen.write("Game Over! You hit a bad mole!\nPress 'r' to restart.", align="center", font=("Arial", 18, "bold"))

# countdown function
def countdown():
    global time_left, game_over_by_bad_mole
    if time_left > 0 and not game_over_by_bad_mole:
        time_left -= 1
        update_timer()
        screen.ontimer(countdown, 1000)
    elif not game_over_by_bad_mole:  # when time is up and no bad mole hit
        mole.hideturtle()
        bad_mole.hideturtle()
        score_pen.goto(0, 0)
        score_pen.write("Time's Up! Press 'r' to try again.", align="center", font=("Arial", 18, "bold"))
        game_over_by_bad_mole = True  # mark if game over because timer

# reset game
def reset_game():
    global score, time_left, game_over_by_bad_mole
    score = 0
    time_left = 60
    game_over_by_bad_mole = False
    mole.showturtle()
    bad_mole.showturtle()
    score_pen.clear()
    score_pen.goto(-250, 260)
    update_score()
    update_timer()
    move_moles()
    countdown()


mole.onclick(whack)
bad_mole.onclick(hit_bad_mole)

screen.listen()
screen.onkey(reset_game, "r")

# start game
update_score()
update_timer()
move_moles()
countdown()

screen.mainloop()