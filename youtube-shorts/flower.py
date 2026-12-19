import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.width(2)
colors = ["hotpink", "gold", "deepskyblue", "lime"]

for i in range(36):
    t.color(colors[i % 4])
    t.circle(150, 60)
    t.left(120)
    t.circle(150, 60)
    t.left(130)

turtle.done()
