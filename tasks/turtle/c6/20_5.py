from tasks.turtle import color as create
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)

def write_word(word, x, y):
    penup()
    goto(x, y)
    for ch in word:
        write(ch, font=("Arial", 30, "bold"))
        forward(30)


hideturtle()
write_word("ПРИВЕТ", -100, 50)
write_word("МИР", -60, -30)
tracer(1)
