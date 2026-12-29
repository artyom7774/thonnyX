from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
for i in range(6):
    color(colors[i])
    for _ in range(3):
        forward(60 + i * 15)
        left(120)
    right(60)
tracer(1)
