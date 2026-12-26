import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["привет мир", "абажур", "rhythm"]

    @staticmethod
    def rtest():
        return [random.choice(["привет мир", "абажур", "молоко и хлеб"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для удаления всех гласных из текста (см. примеры 9.5 и 9.9).
"""

Task.FUNCTION = """
s = input()
vowels = "аеёиоуыэюяАЕЁИОУЫЭЮЯaeiouAEIOU"
print("".join(c for c in s if c not in vowels))
"""
