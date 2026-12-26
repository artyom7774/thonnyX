import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["70", "50", "100"]

    @staticmethod
    def rtest():
        return [f"{random.randint(30, 150)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для решения химической задачи. В организме человека на долю атомов кислорода приходится 65 % массы тела.
1. Найдите массу атомов кислорода для массы своего тела.
"""

Task.FUNCTION = """
m = float(input())
o = m * 65 / 100
print(o)
"""
