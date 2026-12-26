import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["a+b +5 ++7 c+", "1 + 2", "++++"]

    @staticmethod
    def rtest():
        return [random.choice(["a+b +5 ++7 c+", "1 + 2", "++++", "x+1+y"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, удаляющую из текста все знаки «+», за которыми непосредственно не следует цифра.
"""

Task.FUNCTION = """
import re
print(re.sub(r"\\+(?!\\d)", "", input()))
"""
