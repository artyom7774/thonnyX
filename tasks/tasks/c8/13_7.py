import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5 3", "13 5", "10 6"]

    @staticmethod
    def rtest():
        return [f"{c} {a}" for a in [random.randint(3, 30) for _ in range(Task.RTEST)] for c in [a + random.randint(1, 20)]]


Task.INFORMATION = """
Даны гипотенуза и катет прямоугольного треугольника. Напишите программу для нахождения второго катета и площади треугольника.
"""

Task.FUNCTION = """
import math
c, a = map(float, input().split())
b = math.sqrt(c * c - a * a)
print(b)
print(a * b / 2)
"""
