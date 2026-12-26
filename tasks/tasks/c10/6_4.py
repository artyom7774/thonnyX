import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["31\n" + " ".join(str((i % 10) - 5) for i in range(31)), "5\n1 2 3 4 5", "4\n7 7 7 7"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(-20, 10)) for _ in range(n)) for n in [random.randint(1, 31) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Массив хранит информацию о среднесуточной температуре в декабре. Определите количество дней с самой низкой и самой высокой температурой в декабре.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(float, input().split()))
mn, mx = min(a), max(a)
print(sum(1 for v in a if v == mn), sum(1 for v in a if v == mx))
"""
