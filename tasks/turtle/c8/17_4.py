from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())
a = 10

n = 5
for i in range(20, 0, -1):
    side = 10 + a * i
    penup()
    goto(-side / 2, -side / 2)
    pendown()
    for _ in range(4):
        forward(side)
        left(90)
tracer(1)
