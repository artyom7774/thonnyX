import random


class Task:
    RTEST = 0
    CTEST = 1

    @staticmethod
    def ctest():
        return [""]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Натуральное число n называется числом Армстронга, если сумма его цифр, возведённых в степень n (где n — количество цифр в числе), равна самому числу. Например, 153 = 1³ + 5³ + 3³.
1. Напишите программу, которая находит все трёхзначные числа Армстронга.
"""

Task.FUNCTION = """
res = []
for n in range(100, 1000):
    s = str(n)
    if sum(int(d) ** len(s) for d in s) == n:
        res.append(n)
print(*res, sep="\\n")
"""
