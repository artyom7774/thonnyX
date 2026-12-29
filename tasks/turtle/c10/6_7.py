from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

a = [10, 25, 40, 15, 30]
colors = ["red", "green", "blue", "orange", "purple"]
w = 30
gap = 0
h = 150
mx = max(a)
for i, v in enumerate(a):
    x = -len(a) * (w + gap) / 2 + i * (w + gap)
    bh = v / mx * h if mx else 0
    penup()
    goto(x, -75)
    pendown()
    color(colors[i % len(colors)])
    begin_fill()
    for _ in range(2):
        forward(w)
        left(90)
        forward(bh)
        left(90)
    end_fill()
penup()
for i, v in enumerate(a):
    x = -len(a) * (w + gap) / 2 + i * (w + gap) + w / 2
    y = -75 + v / mx * h if mx else -75
    if i == 0:
        goto(x, y)
        pendown()
    else:
        goto(x, y)
tracer(1)
