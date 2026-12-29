from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

import random
word = "Информатика"
x = -len(word) * 10
for ch in word:
    penup()
    goto(x, 0)
    pendown()
    color(random.choice(["red", "green", "blue", "purple", "orange"]))
    write(ch, font=("Arial", 20, "normal"))
    x += 20
tracer(1)
