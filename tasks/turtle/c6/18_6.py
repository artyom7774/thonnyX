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


draw([(20, 0), (20, 80), (0, 60)])
draw([(0, 0), (40, 0)])
draw([(90, 0), (90, 80), (130, 80)])
draw([(90, 40), (120, 40)])
draw([(90, 0), (130, 0)])
draw([(130, 40), (130, 0)])
draw([(180, 0), (180, 50), (220, 50), (220, 0)])
draw([(165, 40), (180, 80)])
penup()
goto(260, 0)
setheading(0)
tracer(1)
