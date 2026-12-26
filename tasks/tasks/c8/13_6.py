import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["7 2", "10 3", "9 4"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100)} {random.randint(1, 30)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Даны два числа. Напишите программу, которая находит частное от деления первого числа на второе и округляет результат до ближайшего целого числа.
"""

Task.FUNCTION = """
a, b = map(float, input().split())
print(round(a / b))
"""
