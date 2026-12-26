import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1", "5", "10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 50)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая будет выводить на экран элементы последовательности троек: 0, 0, 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, ... . Каждый элемент, начиная с четвёртого, равен сумме трёх предыдущих: aₙ = aₙ₋₁ + aₙ₋₂ + aₙ₋₃.
1. По заданному n выведите элемент последовательности.
"""

Task.FUNCTION = """
n = int(input())
a = [0, 0, 1]
while len(a) < n:
    a.append(a[-1] + a[-2] + a[-3])
print(a[n - 1])
"""
