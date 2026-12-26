import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10", "2", "1"]

    @staticmethod
    def rtest():
        return [f"{random.randint(2, 200)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая будет выводить на экран элементы последовательности троек: 0, 0, 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, ... . Каждый элемент, начиная с четвёртого, равен сумме трёх предыдущих: aₙ = aₙ₋₁ + aₙ₋₂ + aₙ₋₃.
2. По заданному x выведите элементы последовательности, меньшие x.
"""

Task.FUNCTION = """
x = int(input())
a = [0, 0, 1]
while a[-1] < x:
    a.append(a[-1] + a[-2] + a[-3])
print(*[v for v in a if v < x])
"""
