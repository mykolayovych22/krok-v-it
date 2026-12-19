import turtle
import random

turtle.bgcolor("black")
turtle.tracer(0)
t = turtle.Turtle()
t.hideturtle()
t.width(2)
colors = ["red", "gold", "deepskyblue",
          "hotpink", "lime", "white"]

def burst(x, y, color):
    t.color(color)
    for i in range(36):
        t.penup()
        t.goto(x, y)
        t.setheading(i * 10)
        t.forward(15)
        t.pendown()
        t.forward(random.randint(50, 100))
        t.dot(6)

for n in range(14):
    x = random.randint(-300, 300)
    y = random.randint(-80, 230)
    burst(x, y, random.choice(colors))
    turtle.update()

turtle.done()
