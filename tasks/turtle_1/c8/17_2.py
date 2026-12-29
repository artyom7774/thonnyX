from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

for i in range(12):
    penup()
    goto(0, i * 30)
    pendown()
    circle(15)
tracer(1)
