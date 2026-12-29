from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

a, b = 30, 40
penup()
goto(-200, 100)
pendown()
write("Текст", font=("Arial", 20, "normal"))
penup()
goto(50, -50)
pendown()
forward(a)
left(90)
forward(b)
goto(50, -50)
tracer(1)
