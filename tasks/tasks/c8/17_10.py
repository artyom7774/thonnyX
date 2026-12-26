import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1 20 3", "10 30 2", "5 5 5"]

    @staticmethod
    def rtest():
        return [f"{n} {n + random.randint(10, 100)} {random.randint(2, 13)}" for n in [random.randint(1, 100) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Выведите наименьшее натуральное число в интервале [n, m], которое является нечётным и не делится на введённое значение x.
"""

Task.FUNCTION = """
n, m, x = map(int, input().split())
ans = -1
for v in range(n, m + 1):
    if v % 2 != 0 and v % x != 0:
        ans = v
        break
print(ans if ans != -1 else "нет")
"""
