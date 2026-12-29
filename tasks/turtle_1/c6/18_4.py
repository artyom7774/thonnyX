from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

for _ in range(3):
    forward(100)
    left(120)
tracer(1)
