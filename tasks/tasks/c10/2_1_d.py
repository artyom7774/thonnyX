import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["шалаш", "Анна", "привет"]

    @staticmethod
    def rtest():
        return [random.choice(["шалаш", "Анна", "привет", "мама", "дом"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы, решающие следующие задачи.
4. Введите строку текста. Определите, является ли это палиндром.
"""

Task.FUNCTION = """
s = input().strip().lower()
print("палиндром" if s == s[::-1] else "не палиндром")
"""
