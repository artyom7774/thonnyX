import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["В 2024 году 5 яблок", "abc", "12 345 и 6"]

    @staticmethod
    def rtest():
        return [f"{random.randint(0, 99)} яблок и {random.randint(0, 99)} груш" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, заменяющую каждое число в заданном тексте символом "?" (см. примеры 9.5 и 9.6).
"""

Task.FUNCTION = """
import re
print(re.sub(r"\\d+", "?", input()))
"""
