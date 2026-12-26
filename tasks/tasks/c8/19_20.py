import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10", "7", "12"]

    @staticmethod
    def rtest():
        return [f"{random.randint(2, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дано натуральное число n. Напишите программу, которая выводит все натуральные числа, меньшие n и взаимно простые с n.
"""

Task.FUNCTION = """
import math
n = int(input())
print(*[v for v in range(1, n) if math.gcd(v, n) == 1])
"""
