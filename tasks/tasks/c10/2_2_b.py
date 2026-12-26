import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "4", "10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Определите, что делает алгоритм, и реализуйте его на Python.
2. Python: a = int(input()); k = 0; s = 1; while k < a: k = k + 1; s = s + 1.0 / k; print(s). При a = 5 программа выводит 3.2833333333333337.
"""

Task.FUNCTION = """
a = int(input())
k = 0
s = 1
while k < a:
    k += 1
    s += 1.0 / k
print(s)
"""
