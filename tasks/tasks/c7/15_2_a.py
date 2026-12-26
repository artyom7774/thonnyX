import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10", "5", "1"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для решения геометрической задачи. 
1. Найдите длину окружности и площадь круга заданного радиуса.
"""

Task.FUNCTION = """
import math
import sys
t = list(map(float, sys.stdin.read().split()))
r = t[0]
print(2 * 3.14 * r)
print(3.14 * r * r)
"""
