import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["Ольга", "Павел", "Максим"]

    @staticmethod
    def rtest():
        return [random.choice(["Ольга", "Павел", "Максим", "Анна", "Иван"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Внесите указанные изменения в программу из примера 7.3:
 
1. После имени пользователя выводите восклицательный знак.
2. Измените программу так, чтобы выводился текст: «Здравствуйте, Ольга. Приятно познакомиться!»
"""

Task.FUNCTION = """
name = input().strip()
print(f"Здравствуйте, {name}. Приятно познакомиться!")
"""
