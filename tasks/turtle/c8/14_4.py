from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

def box(x, y, w, h, col):
    penup()
    goto(x, y)
    pendown()
    color(col)
    begin_fill()
    for _ in range(2):
        forward(w)
        left(90)
        forward(h)
        left(90)
    end_fill()


box(-100, -40, 160, 60, "blue")
box(60, -10, 50, 30, "blue")
penup()
goto(-80, 20)
pendown()
color("black")
begin_fill()
goto(-40, 60)
goto(40, 60)
goto(60, 20)
goto(-80, 20)
end_fill()
box(-80, -70, 30, 30, "black")
box(40, -70, 30, 30, "black")
tracer(1)
