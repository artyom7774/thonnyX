import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10", "0", "42"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 90)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Вводится возраст пользователя в годах. Определите возраст пользователя через 5 лет.
"""

Task.FUNCTION = """
age = int(input())
print(age + 5)
"""
