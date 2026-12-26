import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["6 8", "4 6", "7 9"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 50)} {random.randint(1, 50)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Измените программу из примера 19.13
2. Найдите НОК (наименьшее общее кратное) двух чисел.
"""

Task.FUNCTION = """
import math
a, b = map(int, input().split())
print(a * b // math.gcd(a, b))
"""
