import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.width(2)

def koch(size, depth):
    if depth == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch(size / 3, depth - 1)
            t.left(angle)

flakes = [
    (300, "deepskyblue"),
    (190, "white"),
    (90, "cyan"),
]

for size, color in flakes:
    t.color(color)
    t.penup()
    t.goto(-size / 2, size * 0.29)
    t.pendown()
    for i in range(3):
        koch(size, 4)
        t.right(120)

turtle.done()
