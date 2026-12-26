import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10 20", "7 0", "100 5"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-50, 50)} {random.randint(-50, 50)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, в которой вводятся два числа a и b. Затем первое число уменьшается в 2 раза, а второе увеличивается на 30. Выведите изменённые значения переменных.
"""

Task.FUNCTION = """
a, b = map(float, input().split())
a = a / 2
b = b + 30
print(a, b)
"""
