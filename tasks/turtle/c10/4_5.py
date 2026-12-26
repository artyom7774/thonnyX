from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

vals = [10.0, 20.0, 30.0, 40.0]
colors = ["red", "green", "blue", "orange", "purple"]
total = sum(vals)
start = 0
for v, c in zip(vals, colors):
    ext = 360 * v / total if total else 0
    color(c)
    begin_fill()
    circle(100, ext)
    goto(0, 0)
    end_fill()
    start += ext
tracer(1)
