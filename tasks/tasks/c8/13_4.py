import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3 4", "5 0", "1 2"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-20, 20)} {random.randint(-20, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Даны x и z. Измените программу из примера 13.4 так, чтобы она вычисляла значение выражения a = 2x / √(z² + 9).
"""

Task.FUNCTION = """
import math
x, z = map(float, input().split())
a = 2 * x / math.sqrt(z * z + 9)
print(a)
"""
