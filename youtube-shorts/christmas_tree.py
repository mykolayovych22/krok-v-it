import turtle
import random

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.penup()
lights = ["red", "gold", "deepskyblue", "hotpink"]

for i in range(60):
    t.goto(random.randint(-400, 400), random.randint(-250, 250))
    t.dot(4, "white")

def tier(y, w, color):
    t.goto(-w, y)
    t.color(color)
    t.begin_fill()
    t.goto(w, y)
    t.goto(0, y + w)
    t.goto(-w, y)
    t.end_fill()
    for x in range(-w + 25, w - 10, 30):
        t.goto(x, y + 15)
        t.dot(14, random.choice(lights))

tier(-180, 180, "forestgreen")
tier(-90, 140, "green")
tier(-10, 100, "limegreen")
t.goto(0, 95)
t.dot(40, "gold")
turtle.done()
