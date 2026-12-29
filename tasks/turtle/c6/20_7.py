from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

penup()
goto(0, -80)
pendown()
color("green")
for _ in range(12):
    forward(60)
    backward(60)
    left(30)
penup()
goto(0, 0)
pendown()
color("red")
begin_fill()
circle(25)
end_fill()
tracer(1)
