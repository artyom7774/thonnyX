import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["мама  мыла   раму", "одно", "а б в г"]

    @staticmethod
    def rtest():
        return [" ".join(random.choice(["мама", "мыла", "раму", "кот", "дом"]) for _ in range(random.randint(1, 10))).replace(" ", "  ") for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, определяющую количество слов в тексте, если между любыми двумя словами может быть более одного пробела. Предполагается, что в тексте есть хотя бы одно слово (см. пример 9.2).
"""

Task.FUNCTION = """
s = input()
print(len(s.split()))
"""
