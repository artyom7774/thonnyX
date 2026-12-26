import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["777", "123", "1000"]

    @staticmethod
    def rtest():
        return [f"{random.randint(100, 999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дано натуральное число. Напишите программу, проверяющую, является ли это число трёхзначным и кратна ли сумма его цифр числу 7.
"""

Task.FUNCTION = """
n = int(input())
s = str(n)
print(len(s) == 3 and sum(map(int, s)) % 7 == 0)
"""
