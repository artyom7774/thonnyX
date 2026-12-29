from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

name = "Артём"
penup()
goto(-80, 40)
pendown()
write(name, font=("Arial", 24, "bold"))
penup()
goto(-80, 0)
color("blue")
write(name, font=("Times New Roman", 18, "italic"))
penup()
goto(-80, -40)
color("red")
write(name, font=("Courier", 30, "normal"))
tracer(1)
