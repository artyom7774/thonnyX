import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3", "8", "0"]

    @staticmethod
    def rtest():
        return [f"{random.randint(0, 999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Измените программу из примера 16.2 так, чтобы чётность (нечётность) числа проверялась с помощью выражения x % 2 != 0.
"""

Task.FUNCTION = """
x = int(input())
print("нечётное" if x % 2 != 0 else "чётное")
"""
