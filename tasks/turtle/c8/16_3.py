from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

x = 10.0
penup()
goto(-60, 0)
if x > 0:
    color("red")
    write("положительное", font=("Arial", 18, "normal"))
else:
    color("blue")
    write("не положительное", font=("Arial", 18, "normal"))
tracer(1)
