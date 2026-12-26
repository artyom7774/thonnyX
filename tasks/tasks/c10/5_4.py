import random


class Task:
    RTEST = 0
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\n100\n10 50\n20 100\n100 20", "2\n50\n10 100\n10 10", "4\n10\n100 500\n50 100\n20 300\n10 50"]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Известны данные о площади n стран (в миллионах кв. км) и численности населения (в миллионах жителей). Выведите номера тех стран, плотность населения которых больше x.
"""

Task.FUNCTION = """
n = int(input())
x = float(input())
for i in range(1, n + 1):
    area, pop = map(float, input().split())
    if pop / area > x:
        print(i)
"""
