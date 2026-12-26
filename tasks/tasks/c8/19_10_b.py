import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1 5\n5", "2 10\n9", "1 4\n4"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 5)} {random.randint(6, 12)}\n{random.randint(2, 8)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Постройте таблицы значений заданных функций. 2. y = 2 + (3x³ − 7) / x, x ∈ [a, b]; введите значения a, b и количество точек k. Подсказка: h = (b − a) / (k − 1).
"""

Task.FUNCTION = """
a, b = map(float, input().split())
k = int(input())
for i in range(k):
    x = a + (b - a) * i / (k - 1) if k > 1 else a
    if x == 0:
        continue
    y = 2 + (3 * x ** 3 - 7) / x
    print(x, y)
"""
