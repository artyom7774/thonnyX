import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["17 5", "100 7", "9 3"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 1000)} {random.randint(1, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая запрашивает два целых числа x и y, вычисляет z1 = x // y и z2 = x % y и выводит целую часть от деления и остаток. Затем измените программу так, чтобы она работала с вещественными числами x и y и выводила целую и дробную части частного (например, z1 = int(x / y), z2 = x / y - int(x / y)).
"""

Task.FUNCTION = """
x, y = map(int, input().split())
z1 = x // y
z2 = x % y
print(z1, z2)
xf, yf = float(x), float(y)
q = xf / yf
print(int(q), q - int(q))
"""
