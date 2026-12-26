import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["6\n1 2 3 4 5 6", "4\n10 20 30 40", "2\n7 8"]

    @staticmethod
    def rtest():
        return [f"{n * 2}\n" + " ".join(str(random.randint(1, 100)) for _ in range(n * 2)) for n in [random.randint(1, 10) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Дан одномерный массив с четным числом элементов. Поменяйте местами его «половинки».
"""

Task.FUNCTION = """
n = int(input())
a = list(map(int, input().split()))
h = n // 2
print(*(a[h:] + a[:h]))
"""
