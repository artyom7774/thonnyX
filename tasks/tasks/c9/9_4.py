import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["мама", "аааббб", "привет"]

    @staticmethod
    def rtest():
        return [random.choice(["мама", "аааббб", "привет", "абака", "тест"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, определяющую, какой процент символов введённого текста составляют буквы «а» (см. пример 9.3).
"""

Task.FUNCTION = """
s = input()
print(round(s.count("а") / len(s) * 100, 2) if s else 0)
"""
