import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n2 3 4 5 6", "4\n10 -2 3 7", "3\n1 1 1"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(-9, 9)) for _ in range(n)) for n in [random.randint(3, 10) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Измените программу примера 3.19 так, чтобы на выходе выдавалось произведение первых трех элементов.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(int, input().split()))
print(a[0] * a[1] * a[2])
"""
