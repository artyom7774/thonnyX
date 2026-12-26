import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "10", "1"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 30)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы, решающие следующие задачи.
3. Найдите сумму 1 + 1/2² + 1/3² + ... + 1/N² для заданного N.
"""

Task.FUNCTION = """
n = int(input())
print(sum(1 / (k * k) for k in range(1, n + 1)))
"""
