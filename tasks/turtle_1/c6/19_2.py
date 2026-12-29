from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

for _ in range(8):
    forward(80)
    right(45)
tracer(1)
