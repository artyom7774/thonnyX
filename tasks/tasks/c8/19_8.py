import random


class Task:
    RTEST = 100
    CTEST = 4

    @staticmethod
    def ctest():
        return ["0", "1", "5", "10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(0, 30)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Факториал n — это произведение всех натуральных чисел, не превосходящих n. Обозначим факториал следующим образом: n! Факториал числа 0 по определению равен 1. Напишите программу, которая будет вычислять значение факториала целого неотрицательного числа n. Для проверки можно использовать: 0! = 1; 2! = 2; 5! = 120, 10! = 3 628 800.
"""

Task.FUNCTION = """
n = int(input())
f = 1
for i in range(2, n + 1):
    f *= i
print(f)
"""
