from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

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
