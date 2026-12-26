import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["60", "90", "40"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 178)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для решения геометрической задачи. 
2. Найдите угол при основании равнобедренного треугольника, если известен угол при вершине.
"""

Task.FUNCTION = """
import math
import sys
t = list(map(float, sys.stdin.read().split()))
print((180 - t[0]) / 2)
"""
