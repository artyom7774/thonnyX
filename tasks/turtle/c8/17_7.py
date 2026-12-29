from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())
r = 20

n = 5
for i in range(10):
    penup()
    goto(i * 2 * r, i * 2 * r)
    pendown()
    circle(r)
tracer(1)
