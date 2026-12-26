import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n4 2 9 1 7", "3\n-5 -1 -3", "1\n42"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(-100, 100)) for _ in range(n)) for n in [random.randint(1, 15) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Измените программы примеров 6.1 и 6.2 так, чтобы был найден минимальный элемент массива.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(int, input().split()))
print(min(a))
"""
