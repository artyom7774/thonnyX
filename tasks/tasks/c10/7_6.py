import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n1 2 3 4 5", "4\n10 20 30 40", "1\n7"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(1, 100)) for _ in range(n)) for n in [random.randint(1, 12) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Переставьте первый элемент массива на последнее место, второй — на первое, третий — на второе и так далее.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(int, input().split()))
print(*(a[1:] + a[:1]))
"""
