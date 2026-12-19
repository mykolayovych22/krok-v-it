import turtle

turtle.setup(800, 560)
turtle.bgcolor("black")
turtle.title("Україна")
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

BLUE = "#0057B7"
GOLD = "#FFD500"

def rect(x, y, w, h, color):
    t.penup()
    t.goto(x, y)
    t.color(color)
    t.begin_fill()
    for side in [w, h, w, h]:
        t.forward(side)
        t.left(90)
    t.end_fill()

def xy(x, y):
    return x * 1.8, (118 - y) * 1.8

def shape(points, color, line=False):
    t.penup()
    t.goto(xy(*points[0]))
    if line:
        t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for x, y in points:
        t.goto(xy(x, y))
    t.end_fill()

def mirror(half):
    return half + [(-x, y) for x, y in reversed(half)]

# координати з креслення малого герба України
SHIELD = [
    (0, 1), (81, 1), (81, 176), (80, 183), (77, 189),
    (74, 194), (69, 199), (63, 202), (0, 229),
]

CENTER = [
    (0, 12), (4, 18), (6, 22), (7, 26), (8, 34),
    (6, 79), (6, 87), (7, 95), (8, 103), (10, 111),
    (15, 124), (24, 142), (25, 148), (27, 154), (27, 162),
    (27, 169), (26, 176), (24, 182), (20, 190), (16, 196),
    (11, 202), (3, 208), (0, 212),
]

CENTER_HOLE = [
    (0, 113), (2, 120), (5, 127), (8, 135), (13, 143),
    (15, 147), (16, 153), (17, 160), (17, 165), (17, 170),
    (15, 178), (11, 187), (5, 194), (5, 162), (0, 162),
]

SIDE = [
    (28, 75), (29, 67), (31, 60), (34, 54), (38, 48),
    (42, 42), (48, 36), (53, 32), (60, 28), (60, 172),
    (0, 172), (-5, 162), (-4, 157), (-3, 153), (0, 148),
    (4, 145), (7, 143), (11, 141), (29, 137), (32, 134),
    (34, 131), (35, 128), (35, 125), (33, 122), (32, 120),
    (30, 119), (28, 118), (25, 118), (23, 118),
]

SIDE_HOLE = [
    (34, 110), (37, 112), (40, 114), (42, 118), (44, 121),
    (45, 125), (45, 129), (44, 133), (43, 137), (40, 140),
    (38, 142), (33, 146), (29, 147), (14, 151), (11, 152),
    (8, 154), (7, 156), (5, 159), (5, 162), (50, 162),
    (50, 48), (46, 53), (43, 58), (41, 64), (39, 69),
    (38, 75),
]

SQUARE = [(42, 122), (52, 122), (52, 132), (42, 132)]

# 1. прапор: синє небо над золотим полем
rect(-360, 0, 720, 240, BLUE)
rect(-360, -240, 720, 240, GOLD)

# 2. щит: синє поле і золота рамка
t.pensize(5)
t.pencolor(GOLD)
shape(mirror(SHIELD), BLUE, line=True)

# 3. тризуб: центр і бокові частини
shape(mirror(CENTER), GOLD)
shape(mirror(CENTER_HOLE), BLUE)
for flip in [1, -1]:
    for part, color in [(SIDE, GOLD), (SIDE_HOLE, BLUE), (SQUARE, GOLD)]:
        shape([(flip * x, y) for x, y in part], color)

turtle.done()
