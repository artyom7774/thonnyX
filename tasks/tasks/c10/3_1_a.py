import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1 2 3 4 5", "5 4 3 2 1", "0 0 0 0 0"]

    @staticmethod
    def rtest():
        return [" ".join(str(random.randint(-20, 20)) for _ in range(5)) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Используя примеры 3.14–3.18, выполните следующие задания.
1. Введите 5 чисел и выведите их в одну строку.
"""

Task.FUNCTION = """
a = list(map(int, input().split()))
print(*a)
"""
