import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["20 7", "15 3", "10 5"]

    @staticmethod
    def rtest():
        return [f"{random.randint(2, 50)} {random.randint(2, 10)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задания для примера 19.4.
3. Внесите изменения в программу, чтобы она выводила числа, кратные 3, 5 или введённому числу x.
"""

Task.FUNCTION = """
n, x = map(int, input().split())
for v in range(2, n + 1):
    if v % 3 == 0 or v % 5 == 0 or v % x == 0:
        print(v)
"""
