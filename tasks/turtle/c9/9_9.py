from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

s = "Программирование"
x = -len(s) * 6
for c in s:
    penup()
    goto(x, 0)
    pendown()
    color("blue" if c.isdigit() else "deepskyblue")
    write(c, font=("Arial", 14, "normal"))
    x += 12
tracer(1)
