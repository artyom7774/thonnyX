import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["0 0 3 4\n0 0 6 8", "0 0 1 0\n0 0 2 0", "0 0 3 4\n0 0 4 3"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-10, 10)} {random.randint(-10, 10)} {random.randint(-10, 10)} {random.randint(-10, 10)}\n{random.randint(-10, 10)} {random.randint(-10, 10)} {random.randint(-10, 10)} {random.randint(-10, 10)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программы, решающие следующие задачи.
2. Два отрезка на плоскости заданы координатами их концов. Определите, какой из них короче.
"""

Task.FUNCTION = """
import math
import sys
d = list(map(float, sys.stdin.read().split()))
l1 = math.hypot(d[2] - d[0], d[3] - d[1])
l2 = math.hypot(d[6] - d[4], d[7] - d[5])
print("первый" if l1 < l2 else "второй" if l2 < l1 else "равны")
"""
