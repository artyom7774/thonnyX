import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n160 170 180 150 175", "3\n1 2 3", "4\n5 5 5 5"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(140, 200)) for _ in range(n)) for n in [random.randint(1, 12) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Рост учащихся в классе представлен в виде массива. Определите количество учеников, рост которых превышает средний рост в классе.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(float, input().split()))
avg = sum(a) / n
print(sum(1 for v in a if v > avg))
"""
