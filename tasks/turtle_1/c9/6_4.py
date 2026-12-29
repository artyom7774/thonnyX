from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

import random
words = [("красный", "red"), ("синий", "blue"), ("зелёный", "green")]
word, col = random.choice(words)
penup()
goto(-60, 0)
pendown()
color(col)
write(word, font=("Arial", 24, "bold"))
tracer(1)
