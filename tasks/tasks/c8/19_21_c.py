import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["8 12", "5 10", "6 9"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, b - 1)} {b}" for b in [random.randint(2, 30) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Измените программу из примера 19.13
3. Вводятся числитель и знаменатель правильной дроби. Сократите дробь.
"""

Task.FUNCTION = """
import math
a, b = map(int, input().split())
g = math.gcd(a, b)
print(a // g, b // g)
"""
