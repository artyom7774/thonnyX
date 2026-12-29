from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

def polygon(points):
    penup()
    goto(points[0])
    pendown()
    for p in points[1:]:
        goto(p)
    penup()


polygon([(0, 0), (80, 0), (80, 80), (0, 80), (0, 0)])
polygon([(0, 80), (40, 130), (80, 80), (0, 80)])
polygon([(100, 0), (160, 0), (160, 50), (100, 50), (100, 0)])
polygon([(100, 50), (130, 85), (160, 50), (100, 50)])
tracer(1)
