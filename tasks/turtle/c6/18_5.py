from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

def draw(points):
    penup()
    goto(points[0])
    pendown()
    for p in points[1:]:
        goto(p)
    penup()


draw([(0, 0), (80, 0), (80, 80), (0, 80), (0, 0)])
draw([(120, 0), (230, 0), (230, 50), (120, 50), (120, 0)])
draw([(0, 120), (90, 120), (0, 210), (0, 120)])
draw([(130, 120), (220, 120), (175, 210), (130, 120)])
tracer(1)
