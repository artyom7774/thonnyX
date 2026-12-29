from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

colors = ["red", "orange", "green", "blue", "purple"]
for i in range(5):
    color(colors[i])
    for _ in range(4):
        forward(120 - i * 15)
        left(90)
tracer(1)
