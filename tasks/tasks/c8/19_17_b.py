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
2. Напишите программу, которая находит все четырёхзначные числа Армстронга.
"""

Task.FUNCTION = """
res = []
for n in range(1000, 10000):
    s = str(n)
    if sum(int(d) ** len(s) for d in s) == n:
        res.append(n)
print(*res, sep="\\n")
"""
