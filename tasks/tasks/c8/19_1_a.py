import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "2", "10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(2, 30)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задания для примера 19.4.
1. Внесите изменения в программу, чтобы числа выводились в обратном порядке — от большего к 2.
"""

Task.FUNCTION = """
n = int(input())
for v in range(n, 1, -1):
    print(v)
"""
