import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["2500", "1000", "12345"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы для решения задач. Используйте операции // и %.
3. Дана масса в граммах. Переведите её в килограммы и граммы.
"""

Task.FUNCTION = """
g = int(input())
print(g // 1000, g % 1000)
"""
