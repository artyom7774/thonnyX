from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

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
