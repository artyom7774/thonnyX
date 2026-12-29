from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

def tri(x, y, side):
    penup()
    goto(x, y)
    pendown()
    for _ in range(3):
        forward(side)
        left(120)


n = 5
for i in range(n):
    tri(i * 30, 120, 25)
tracer(1)
