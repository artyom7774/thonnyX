from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

import random
words = ["Python", "учит", "думать", "быстро"]
y = 100
size = 12
for w in words:
    penup()
    goto(-150, y)
    pendown()
    color(random.choice(["red", "green", "blue", "purple", "orange"]))
    write(w, font=("Arial", size, "normal"))
    y -= 50
    size += 5
tracer(1)
