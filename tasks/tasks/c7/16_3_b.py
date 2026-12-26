import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["83", "91", "19"]

    @staticmethod
    def rtest():
        return [f"{random.randint(10, 99)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы для решения задач. Используйте операции // и %.
2. Задано двузначное число. Найдите разность между числом десятков и числом единиц.
"""

Task.FUNCTION = """
b = int(input())
print(b // 10 - b % 10)
"""
