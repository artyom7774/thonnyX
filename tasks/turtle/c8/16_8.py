from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

r1, r2, cx, cy = 20, 40, 0, 0
penup()
goto(cx, cy - r1)
pendown()
circle(r1)
penup()
goto(cx, cy - r2)
pendown()
circle(r2)
tracer(1)
