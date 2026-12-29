from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

name = "Максим"
penup()
goto(70, 70)
pendown()
write("Как тебя зовут?", font=("Arial", 14, "normal"))
penup()
goto(70, 40)
pendown()
write(f"Здравствуйте, {name}", font=("Arial", 14, "normal"))
tracer(1)
