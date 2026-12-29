from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

def mushroom(x, y, s):
    penup()
    goto(x, y)
    pendown()
    color("red")
    begin_fill()
    goto(x + s, y)
    goto(x + s / 2, y + s * 0.7)
    goto(x, y)
    end_fill()
    color("white")
    penup()
    goto(x + s * 0.35, y - s * 0.6)
    pendown()
    begin_fill()
    for _ in range(2):
        forward(s * 0.3)
        left(90)
        forward(s * 0.6)
        left(90)
    end_fill()


for i in range(6):
    mushroom(-250 + i * 90, 100 - (i % 2) * 120, 50)
tracer(1)
