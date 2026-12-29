from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

penup()
goto(0, 0)
pendown()
color("brown")
begin_fill()
for _ in range(2):
    forward(30)
    left(90)
    forward(100)
    left(90)
end_fill()
penup()
goto(-70, 100)
pendown()
color("green")
begin_fill()
goto(70, 100)
goto(0, 180)
goto(-70, 100)
end_fill()
tracer(1)
