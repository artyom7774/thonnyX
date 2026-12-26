import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["24 36 48 60 72", "12 18 30 42", "10 15 25 35"]

    @staticmethod
    def rtest():
        return [" ".join(str(random.randint(12, 36)) for _ in range(random.randint(5, 8))) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Измените программу из примера 19.13
1. Найдите НОД более четырёх чисел.
"""

Task.FUNCTION = """
import math
import sys
nums = list(map(int, sys.stdin.read().split()))
g = 0
for v in nums:
    g = math.gcd(g, v)
print(g)
"""
