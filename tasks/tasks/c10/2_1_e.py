import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["8 12", "7 3", "100 25"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100)} {random.randint(1, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы, решающие следующие задачи.
5. Введите два целых числа, которые являются числителем и знаменателем дроби. Сократите дробь, выведите числитель и знаменатель. Подсказка: вы можете использовать алгоритм Евклида.
"""

Task.FUNCTION = """
import math
a, b = map(int, input().split())
g = math.gcd(a, b)
print(a // g, b // g)
"""
