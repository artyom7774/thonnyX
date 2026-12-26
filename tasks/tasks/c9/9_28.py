import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["(10 + 7) / 3", "(100 + 25) / 10", "(5 + 5) / 7"]

    @staticmethod
    def rtest():
        return [f"({random.randint(-50, 50)} + {random.randint(-50, 50)}) / {random.randint(1, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для решения задачи. Строка представляет собой запись следующего вида: «(a + b) / c». Выделите из записи числа и найдите целую часть от деления и остаток. Числа, входящие в выражение, являются целыми и состоят не более чем из девяти цифр (см. пример 9.14).
"""

Task.FUNCTION = """
import re
s = input().strip()
m = re.fullmatch(r"\\s*\\(\\s*(-?\\d+)\\s*\\+\\s*(-?\\d+)\\s*\\)\\s*/\\s*(\\d+)\\s*", s)
a, b, c = int(m.group(1)), int(m.group(2)), int(m.group(3))
x = a + b
print(x // c, x % c)
"""
