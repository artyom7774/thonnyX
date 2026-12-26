import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["4321", "4312", "9876"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1000, 9999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дано натуральное число. Напишите программу, проверяющую, является ли это число четырёхзначным и расположены ли его цифры в порядке убывания.
"""

Task.FUNCTION = """
n = int(input())
s = str(n)
print(len(s) == 4 and all(s[i] > s[i + 1] for i in range(3)))
"""
