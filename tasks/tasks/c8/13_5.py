import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1 2 3", "10 20 30", "4 5 9"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-50, 50)} {random.randint(-50, 50)} {random.randint(-50, 50)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Даны три числа. Напишите программу для нахождения среднего арифметического этих чисел.
"""

Task.FUNCTION = """
a, b, c = map(float, input().split())
print((a + b + c) / 3)
"""
