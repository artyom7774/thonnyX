import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["playing reading", "singing", "test"]

    @staticmethod
    def rtest():
        return [random.choice(["playing reading", "singing", "test", "going"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая заменяет в заданном тексте из латинских букв все вхождения «ing» на «ed» (см. пример 9.7).
"""

Task.FUNCTION = """
print(input().replace("ing", "ed"))
"""
