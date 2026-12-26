import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["12321", "6776", "12335"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1000, 99999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Число является палиндромом, если оно одинаково читается слева направо и справа налево. Напишите программу, которая по введенному натуральному числу определит, является оно палиндромом или нет. Примеры: 12321, 6776 — палиндромы, 12335 — нет.
"""

Task.FUNCTION = """
n = input().strip()
print("палиндром" if n == n[::-1] else "не палиндром")
"""
