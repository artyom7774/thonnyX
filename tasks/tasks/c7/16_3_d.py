import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["35000", "9999", "10000"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы для решения задач. Используйте операции // и %.
4. Площадь участка измеряется в арах. Найдите количество полных км².
"""

Task.FUNCTION = """
s = int(input())
print(s // 10000)
"""
