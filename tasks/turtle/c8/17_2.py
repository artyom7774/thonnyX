from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

for i in range(12):
    penup()
    goto(0, i * 30)
    pendown()
    circle(15)
tracer(1)
