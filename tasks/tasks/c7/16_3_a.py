import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["47", "10", "99"]

    @staticmethod
    def rtest():
        return [f"{random.randint(10, 99)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы для решения задач. Используйте операции // и %.
1. Задано двузначное число. Найдите среднее арифметическое его цифр.
"""

Task.FUNCTION = """
a = int(input())

print((a // 10 + a % 10) / 2)
"""
