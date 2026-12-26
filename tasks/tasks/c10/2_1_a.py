import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["123", "7", "1000"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 10000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы, решающие следующие задачи.
1. Определить последнюю цифру натурального числа N.
"""

Task.FUNCTION = """
n = int(input())
print(n % 10)
"""
