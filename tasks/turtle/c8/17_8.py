from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

n = 5
for i in range(n):
    r = 10 + i * 20
    penup()
    goto(0, -r)
    pendown()
    color(1 - i / max(n, 1), i / max(n, 1), 0.5)
    circle(r)
tracer(1)
