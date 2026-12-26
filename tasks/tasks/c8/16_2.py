import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "-3", "0"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-100, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Какие изменения следует внести в программу из примера 16.1, чтобы она выводила один из трёх вариантов: «положительное», «отрицательное», «ноль»?
"""

Task.FUNCTION = """
x = int(input())
if x > 0:
    print("положительное")
elif x < 0:
    print("отрицательное")
else:
    print("ноль")
"""
