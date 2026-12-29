from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())
r = 20

n = 5
d = 2 * r
for y in range(150, -151, -d):
    for x in range(-250, 251, d):
        penup()
        goto(x, y)
        pendown()
        circle(r)
tracer(1)
