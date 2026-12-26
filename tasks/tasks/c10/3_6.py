import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\n165\n170\n156", "5\n150\n160\n155\n170\n165", "1\n172"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + "\n".join(str(random.randint(140, 200)) for _ in range(n)) for n in [random.randint(1, 10) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Введите рост учеников в вашем классе, организовав ввод следующим образом: Введите количество учеников в классе: 15 Введите рост учеников Номер ученика 1: 165 Номер ученика 2: 170 Номер ученика 3: 156
"""

Task.FUNCTION = """
n = int(input())
heights = [int(input()) for _ in range(n)]
for i, h in enumerate(heights, 1):
    print(f"Номер ученика {i}: {h}")
"""
