from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
x = 10

n = 5
side = 400
while side > 0:
    penup()
    goto(-side / 2, -side / 2)
    pendown()
    for _ in range(4):
        forward(side)
        left(90)
    side -= x
tracer(1)
