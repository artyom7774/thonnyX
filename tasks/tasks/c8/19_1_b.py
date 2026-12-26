import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10", "7", "2"]

    @staticmethod
    def rtest():
        return [f"{random.randint(2, 30)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задания для примера 19.4.
2. Какие изменения нужно внести в программу, чтобы выводить все чётные числа, меньшие введённого числа x?
"""

Task.FUNCTION = """
x = int(input())
for v in range(2, x, 2):
    print(v)
"""
