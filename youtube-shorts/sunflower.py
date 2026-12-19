import turtle
import math

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.penup()

# пелюстки
t.color("gold")
for i in range(30):
    t.goto(0, 0)
    t.setheading(i * 12)
    t.forward(100)
    t.right(30)
    t.begin_fill()
    t.circle(90, 60)
    t.left(120)
    t.circle(90, 60)
    t.end_fill()

# насінини: золотий кут 137.5°
for n in range(450):
    angle = math.radians(n * 137.5)
    r = 5 * math.sqrt(n)
    x = r * math.cos(angle)
    y = r * math.sin(angle)
    t.goto(x, y)
    color = "#0057B7" if n % 2 else "royalblue"
    t.dot(8, color)

turtle.done()
