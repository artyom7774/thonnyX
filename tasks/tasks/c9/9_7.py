import random


class Task:
    RTEST = 100
    CTEST = 4

    @staticmethod
    def ctest():
        return ["(a+b)*c", ")(", "((a+b)", "(a+b))"]

    @staticmethod
    def rtest():
        return [random.choice(["(a+b)*c", ")( ", "((a+b)", "(a+b))", "(()())", ""]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дан текст. Напишите программу, которая проверяет, правильно ли в нём расставлены круглые скобки. Если нет, выведите соответствующее сообщение: «Открывающих скобок больше (меньше), чем закрывающих» или «Закрывающая скобка стоит раньше открывающей».
"""

Task.FUNCTION = """
s = input()
bal = 0
bad = False
for c in s:
    if c == "(":
        bal += 1
    elif c == ")":
        bal -= 1
        if bal < 0:
            bad = True
            break
if bad:
    print("Закрывающая скобка стоит раньше открывающей")
elif bal > 0:
    print("Открывающих скобок больше, чем закрывающих")
elif bal < 0:
    print("Открывающих скобок меньше, чем закрывающих")
else:
    print("Скобки расставлены правильно")
"""
