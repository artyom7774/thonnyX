import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "1", "10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задания для примера 19.4.
4. Измените программу так, чтобы можно было выводить все числа последовательности, заданной формулой aₙ = n / (n² + 1) (пример 19.1).
"""

Task.FUNCTION = """
n = int(input())
for i in range(1, n + 1):
    print(i / (i * i + 1))
"""
