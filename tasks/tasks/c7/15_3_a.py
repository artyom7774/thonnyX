import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["60 120", "80 240", "90 45"]

    @staticmethod
    def rtest():
        return [f"{random.randint(10, 90)} {random.randint(20, 300)}" for i in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, решающую задачу по физике.
1. Велосипедист едет с постоянной скоростью v км/ч. За сколько минут он преодолеет расстояние в s км?
"""

Task.FUNCTION = """
import sys
t = list(map(float, sys.stdin.read().split()))
v, s = t[0], t[1]
print(s / v * 60)
"""
