from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

import random
n = 5
colors = ["red", "orange", "green", "blue", "purple"]
for i in range(n):
    penup()
    goto(random.randint(-200, 100), random.randint(-150, 100))
    pendown()
    color(colors[i % len(colors)])
    circle(random.randint(10, 40))
tracer(1)
