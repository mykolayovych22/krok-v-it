import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.left(90)
t.penup()
t.goto(0, -250)
t.pendown()

def tree(size, level):
    if level == 0:
        t.dot(10, "gold")
        return
    t.width(level)
    t.color("deepskyblue")
    t.forward(size)
    t.left(28)
    tree(size * 0.75, level - 1)
    t.right(56)
    tree(size * 0.75, level - 1)
    t.left(28)
    t.backward(size)

tree(95, 10)
turtle.done()
