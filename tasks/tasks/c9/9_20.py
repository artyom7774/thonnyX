import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["a,b.c:d;e", "уже есть пробел, тут", "конец."]

    @staticmethod
    def rtest():
        return [random.choice(["a,b.c:d;e", "уже есть пробел, тут", "конец.", "1,2,3"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая вставляет пробел после каждого знака препинания (".", ",", ":", ";") в заданном тексте, если его нет (см. пример 9.10).
"""

Task.FUNCTION = """
import re
print(re.sub(r"([.,:;])(?=\\S)", r"\\1 ", input()))
"""
