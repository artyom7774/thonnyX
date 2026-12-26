import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["12 + 7", "10 - 25", "-5+-3"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-100, 100)} {random.choice(['+', '-'])} {random.randint(-100, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, решающую задачу. Строка представляет собой запись следующего вида: «а ± b». Найдите значение выражения. Вместо знака «±» может быть знак «+» или знак «-». Числа a и b целые и состоят не более чем из девяти цифр (см. пример 9.14).
"""

Task.FUNCTION = """
import re
s = input().strip()
m = re.fullmatch(r"\\s*(-?\\d+)\\s*([+-])\\s*(-?\\d+)\\s*", s)
a, op, b = int(m.group(1)), m.group(2), int(m.group(3))
print(a + b if op == "+" else a - b)
"""
