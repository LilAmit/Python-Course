import turtle
pen = turtle.Turtle()

pen.speed(1)
pen.hideturtle()

pen.penup()
pen.goto(100, 150)
pen.pendown()

current_pos = pen.position()

pos_text = f"Current position: {current_pos}"

pen.write(pos_text, font=("David", 20, "normal"), align="right")

pen.dot(8, "blue")

turtle.done()