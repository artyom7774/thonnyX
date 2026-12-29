from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())
x = 10

n = 5
if x % 2 == 0:
    color("green")
    begin_fill()
    for _ in range(2):
        forward(80)
        left(90)
        forward(50)
        left(90)
    end_fill()
else:
    color("red")
    begin_fill()
    circle(40)
    end_fill()
tracer(1)
