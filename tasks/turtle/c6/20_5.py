from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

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
