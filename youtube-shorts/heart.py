import turtle
import math

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.width(3)
colors = ["red", "deeppink", "hotpink", "pink"]

def heart(a):
    x = 16 * math.sin(a) ** 3
    y = (13 * math.cos(a) - 5 * math.cos(2 * a)
         - 2 * math.cos(3 * a) - math.cos(4 * a))
    return x, y

for n in range(16):
    t.color(colors[n % 4])
    t.penup()
    for i in range(101):
        x, y = heart(i * math.pi / 50)
        t.goto(x * (20 - n), y * (20 - n))
        t.pendown()

turtle.done()
