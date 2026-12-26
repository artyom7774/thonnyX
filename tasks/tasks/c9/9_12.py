import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["мама мыла раму", "абажур", "нет буквы"]

    @staticmethod
    def rtest():
        return [random.choice(["мама мыла раму", "абажур", "нет буквы", "ананас"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, заменяющую в заданном тексте каждую букву «а» на символ «*» (см. пример 9.6).
"""

Task.FUNCTION = """
print(input().replace("а", "*"))
"""
