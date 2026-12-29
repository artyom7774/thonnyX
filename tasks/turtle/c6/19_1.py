from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

penup()
goto(-50, -50)
pendown()
for _ in range(4):
    forward(100)
    left(90)
penup()
goto(-50, 50)
pendown()
goto(0, 110)
goto(50, 50)
goto(-50, 50)
penup()
tracer(1)
