from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

penup()
hideturtle()
x = -180
for d in range(10):
    goto(x, 0)
    write(str(d), font=("Arial", 36, "normal"))
    x += 40
tracer(1)
