"""
Напишите программу, рисующую ряд фигур по краю графического окна. Используйте фигуры, которые вы нарисовали в задании 6. Используйте библиотеку turtle.
(Упр 18.7)
"""

from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

variant, s, n = 1, 50, 4
for i in range(n):
    penup()
    goto(i * (s + 10), 0)
    pendown()
    if variant == 1:
        for _ in range(4):
            forward(s)
            left(90)
    elif variant == 2:
        for _ in range(2):
            forward(s)
            left(90)
            forward(s // 2)
            left(90)
    else:
        for _ in range(3):
            forward(s)
            left(120)
tracer(1)
