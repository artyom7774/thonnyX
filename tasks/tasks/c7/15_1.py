import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1 2 3", "4 5 6", "0 1 2"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 10)} {random.randint(1, 10)} {random.randint(1, 10)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Даны x, y, z. Напишите программу для вычисления значений арифметических выражений:
 
1. a = (x + y − z) / (x² + 2).
2. a = 5(2x − z) / (3 + y²).
3. a = (1 + z) · (x + y / (x² + 4)) / (2 + 1 / (x² + 4)).
"""

Task.FUNCTION = """
x, y, z = map(float, input().split())
print((x + y - z) / (x * x + 2))
print(5 * (2 * x - z) / (3 + y * y))
print((1 + z) * (x + y / (x * x + 4)) / (2 + 1 / (x * x + 4)))
"""
