from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())
r = 20

r1, r2, r3 = 20, 40, 60
for r, c in [(r3, "red"), (r2, "white"), (r1, "red")]:
    penup()
    goto(0, -r)
    pendown()
    color(c)
    begin_fill()
    circle(r)
    end_fill()
tracer(1)
