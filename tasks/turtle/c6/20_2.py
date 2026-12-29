from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

def rect(x, y, w, h, col):
    penup()
    goto(x, y)
    pendown()
    color(col)
    begin_fill()
    for _ in range(2):
        forward(w)
        left(90)
        forward(h)
        left(90)
    end_fill()


def triangle(points, col):
    penup()
    goto(points[0])
    pendown()
    color(col)
    begin_fill()
    for p in points[1:]:
        goto(p)
    end_fill()


rect(-60, -60, 120, 80, "lightblue")
triangle([(-80, 20), (80, 20), (0, 90)], "brown")
rect(-15, -60, 30, 45, "saddlebrown")
rect(25, -30, 25, 25, "yellow")
rect(110, -60, 20, 100, "brown")
triangle([(80, 40), (160, 40), (120, 130)], "green")
tracer(1)
