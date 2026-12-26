import random


class Task:
    RTEST = 100
    CTEST = 4

    @staticmethod
    def ctest():
        return ["Ала", "Анна", "привет", "шалаш"]

    @staticmethod
    def rtest():
        return [random.choice(["Ала", "Анна", "привет", "шалаш", "дом"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Измените функцию CheckPalindrome из примера 9.11 так, чтобы слова, начинающиеся с заглавной буквы, также считались палиндромами, например «Ала».
"""

Task.FUNCTION = """
word = input().strip().lower()
print("палиндром" if word == word[::-1] else "не палиндром")
"""
