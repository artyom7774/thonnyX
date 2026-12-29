from tasks.turtle import color as create, as_template
import typing
if typing.TYPE_CHECKING:
    from turtle import *
tracer(0)
colormode(255)
as_template(globals())

s = "Программирование"
x = -len(s) * 6
for i, c in enumerate(s):
    right = s[i + 1] if i + 1 < len(s) else " "
    penup()
    goto(x, 0)
    pendown()
    if c.lower() == "а" and (right in " .,!?" or not right.isalpha()):
        color("blue")
    else:
        color("deepskyblue")
    write(c, font=("Arial", 14, "normal"))
    x += 12
words = s.split()
print(round(sum(1 for w in words if w.rstrip(".,!?").lower().endswith("а")) / len(words) * 100, 2))
tracer(1)
