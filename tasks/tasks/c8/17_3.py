import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n1 10", "3\n2 6", "7\n0 4"]

    @staticmethod
    def rtest():
        return [f"{random.randint(2, 9)}\n{random.randint(1, 5)} {random.randint(6, 12)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Измените программу из примера 17.2. Пользователь указывает значение второго множителя, а также начальное и конечное значения первого множителя.
"""

Task.FUNCTION = """
b = int(input())
a1, a2 = map(int, input().split())
for a in range(a1, a2 + 1):
    print(a, "*", b, "=", a * b)
"""
