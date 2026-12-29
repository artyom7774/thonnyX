from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

n = 4
xs = [0, 100, 100, 0]
ys = [0, 0, 100, 100]
i, j = 1, 3


def go(idx):
    goto(xs[idx], ys[idx])


penup()
go(0)
pendown()
for k in range(1, n):
    go(k)
go(0)
penup()
go(i - 1)
pendown()
go(j - 1)
tracer(1)
