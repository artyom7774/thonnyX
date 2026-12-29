from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

import random
n, t = 20, 3
pensize(t)
for _ in range(n):
    x = random.randint(-200, 200)
    y = random.randint(-150, 150)
    penup()
    goto(x, y)
    pendown()
    forward(30)
tracer(1)
