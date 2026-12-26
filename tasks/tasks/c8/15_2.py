import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3", "4", "0"]

    @staticmethod
    def rtest():
        return [f"{random.randint(0, 999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
В Python чётность числа можно проверить выражением x % 2 != 0. Измените программу из примера 15.2 так, чтобы чётность (нечётность) числа проверялась с помощью этого выражения.
"""

Task.FUNCTION = """
x = int(input())
print(x % 2 != 0)
"""
