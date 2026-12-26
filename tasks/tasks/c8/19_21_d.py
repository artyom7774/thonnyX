import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1 2 1 3", "3 4 3 4", "1 2 1 4"]

    @staticmethod
    def rtest():
        return [f"{a} {b} {c} {d}" for b in [random.randint(2, 12) for _ in range(Task.RTEST)] for d in [random.randint(2, 12) for _ in range(1)] for a in [random.randint(1, b - 1)] for c in [random.randint(1, d - 1)]]


Task.INFORMATION = """
Измените программу из примера 19.13
4. Две правильные дроби заданы своими числителями и знаменателями. Найдите их сумму. Ответ выведите в виде смешанной дроби.
"""

Task.FUNCTION = """
from fractions import Fraction
a, b, c, d = map(int, input().split())
s = Fraction(a, b) + Fraction(c, d)
whole, rem = divmod(s.numerator, s.denominator)
if whole == 0:
    print(f"{rem}/{s.denominator}")
elif rem == 0:
    print(whole)
else:
    print(f"{whole} {rem}/{s.denominator}")
"""
