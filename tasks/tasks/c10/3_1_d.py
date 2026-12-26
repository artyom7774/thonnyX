import random


class Task:
    RTEST = 0
    CTEST = 1

    @staticmethod
    def ctest():
        return [""]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Используя примеры 3.14–3.18, выполните следующие задания.
4. Выведите элементы массива, описанного в примере 3.16.
"""

Task.FUNCTION = """
a = [12, 5, 8, 3, 15]
print(*a)
"""
