import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3 8", "4 6", "7 5"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100)} {random.randint(1, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Даны два положительных числа x и y. Определите, верно ли, что первое число меньше второго и хотя бы одно из них нечётное. Выведите True или False.
"""

Task.FUNCTION = """
x, y = map(int, input().split())
print(x < y and (x % 2 != 0 or y % 2 != 0))
"""
