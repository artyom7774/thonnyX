import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10 3", "7 2", "1 8"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100)} {random.randint(1, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Даны два числа. Напишите программу для нахождения частного этих чисел. Округлите результат до десятых, оставив в дробной части одну цифру.
"""

Task.FUNCTION = """
a, b = map(float, input().split())
print(round(a / b, 1))
"""
