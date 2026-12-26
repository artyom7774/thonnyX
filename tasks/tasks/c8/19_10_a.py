import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1", "0.5", "2"]

    @staticmethod
    def rtest():
        return [f"{random.choice([0.5, 1, 1.5, 2, 3])}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Постройте таблицы значений заданных функций. 1. y = x² − 5x − 3, x ∈ [−3, 3]; введите значение шага h.
"""

Task.FUNCTION = """
h = float(input())
x = -3.0
while x <= 3.00001:
    print(x, x * x - 5 * x - 3)
    x += h
"""
