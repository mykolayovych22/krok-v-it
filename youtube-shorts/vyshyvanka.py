import turtle

turtle.bgcolor("white")
turtle.setup(800, 400)
turtle.tracer(4)
t = turtle.Turtle()
t.hideturtle()
t.width(3)

star = [
    "....R....",
    "...RBR...",
    "..RBRBR..",
    ".RBR.RBR.",
    "RBR.B.RBR",
    ".RBR.RBR.",
    "..RBRBR..",
    "...RBR...",
    "....R....",
]
colors = {"R": "red", "B": "black"}

def cross(x, y, color):
    t.color(color)
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.goto(x + 10, y + 10)
    t.penup()
    t.goto(x + 10, y)
    t.pendown()
    t.goto(x, y + 10)

for copy in range(-2, 3):
    x0 = copy * 140
    for row in range(9):
        for col in range(9):
            c = star[row][col]
            if c != ".":
                cross(x0 + col * 13 - 60, 55 - row * 13,
                      colors[c])
    for col in range(11):
        cross(x0 + col * 13 - 70, -95, "red")
        cross(x0 + col * 13 - 70, 85, "red")

turtle.done()
