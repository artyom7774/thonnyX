import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "0", "-3"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-100, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая выводит True или False в зависимости от того, является ли введённое число x положительным.
"""

Task.FUNCTION = """
x = int(input())
print(x > 0)
"""
