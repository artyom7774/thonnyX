from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

a = [10, 25, 40, 15, 30]
mx = max(a)
step = 300 / max(len(a) - 1, 1)
for i, v in enumerate(a):
    x = -150 + i * step
    y = -75 + v / mx * 150 if mx else -75
    if i == 0:
        penup()
        goto(x, y)
        pendown()
    else:
        penup()
        goto(x, y)
        pendown()
        dot(4)
print("да")
tracer(1)
