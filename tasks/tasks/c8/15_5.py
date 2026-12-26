import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1234", "999", "-5678"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-20000, 20000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая выводит True или False в зависимости от того, является ли введённое число x четырёхзначным.
"""

Task.FUNCTION = """
x = int(input())
print(1000 <= abs(x) <= 9999)
"""
