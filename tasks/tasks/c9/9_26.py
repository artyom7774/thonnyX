import random


class Task:
    RTEST = 100
    CTEST = 5

    @staticmethod
    def ctest():
        return ["12.5", "-3,14", "abc", "12a", "+7"]

    @staticmethod
    def rtest():
        return [random.choice(["12.5", "-3,14", "abc", "12a", "+7", "0.0"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дан текст. Напишите программу, которая проверяет, может ли этот текст быть записью действительного числа.
"""

Task.FUNCTION = """
import re
s = input().strip()
print(bool(re.fullmatch(r"[+-]?\\d+([.,]\\d+)?", s)))
"""
