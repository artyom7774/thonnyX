import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["box example", "xerox", "no letter"]

    @staticmethod
    def rtest():
        return [random.choice(["box example", "xerox", "no letter", "xylophone"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая заменяет в заданном тексте из латинских букв все вхождения «x» на «ks» (см. пример 9.7).
"""

Task.FUNCTION = """
print(input().replace("x", "ks"))
"""
