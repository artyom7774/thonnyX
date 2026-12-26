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
Напишите программу для вычисления значений числовых выражений:
 
1. 23 + 45 · 11 – 15.
2. (37 + 2 · 27) / 41.
3. (5638 – 2347) / 49 + (123 · 756) / 4455.
"""

Task.FUNCTION = """
print(23 + 45 * 11 - 15)
print((37 + 2 * 27) / 41)
print((5638 - 2347) / 49 + (123 * 756) / 4455)
"""
