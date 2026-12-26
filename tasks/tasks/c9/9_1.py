import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["Привет! Как дела? Хорошо.", "Одно предложение", "А? Б! В."]

    @staticmethod
    def rtest():
        return [random.choice(["Привет! Как дела? Хорошо.", "Одно предложение", "А? Б! В."]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для определения количества предложений в тексте. Предложение заканчивается одним из трех символов: «.», «?», «!». Предполагается, что в тексте имеется хотя бы одно предложение (см. пример 9.2).
"""

Task.FUNCTION = """
s = input()
print(sum(1 for c in s if c in ".?!"))
"""
