import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["2 3 4", "10 5 2", "1 2 3"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-20, 20)} {random.randint(-20, 20)} {random.randint(-20, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Внесите необходимые изменения в программу примера 14.3 так, чтобы шаги выполнялись в том порядке, в котором они записаны, т.е. сначала сложение, а затем умножение.
"""

Task.FUNCTION = """
a, b, c = map(int, input().split())
print((a + b) * c)
"""
