import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["quick question", "qwerty", "no queue"]

    @staticmethod
    def rtest():
        return [random.choice(["quick question", "qwerty", "no queue", "qqq"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, добавляющую букву «u» после каждой латинской буквы «q» в заданном тексте (см. пример 9.10).
"""

Task.FUNCTION = """
print(input().replace("q", "qu"))
"""
