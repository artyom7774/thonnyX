from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())
r = 20

import random
n = 5
n = 5
for _ in range(n):
    x = random.randint(-200, 200)
    y = random.randint(-150, 150)
    penup()
    goto(x, y)
    pendown()
    circle(min(r, 20))
tracer(1)
