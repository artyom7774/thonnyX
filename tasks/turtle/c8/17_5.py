from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

for i in range(20):
    side = 300 - i * 12
    penup()
    goto(-side / 2, -side / 2)
    pendown()
    color(i / 20, 0.3, 1 - i / 20)
    for _ in range(4):
        forward(side)
        left(90)
tracer(1)
