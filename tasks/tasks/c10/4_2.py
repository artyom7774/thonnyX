import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n4 5 3 2 5", "3\n10 20 30", "4\n2 2 2 2"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(1, 10)) for _ in range(n)) for n in [random.randint(1, 10) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
К задаче из примера 4.3 добавьте вывод среднего балла.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(float, input().split()))
print(sum(a) / n)
"""
