import random


class Task:
    RTEST = 100
    CTEST = 2

    @staticmethod
    def ctest():
        return ["10 20 20 30 30 40", "100 60 50 30 25 15"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100)} {random.randint(10, 60)} {random.randint(1, 100)} {random.randint(10, 60)} {random.randint(1, 100)} {random.randint(10, 60)}" for i in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, решающую задачу по физике.
2. Автомобиль преодолевает первую часть пути длиной s1 км за t1 мин, часть пути длиной s2 км за t2 мин и часть пути длиной s3 км за t3 мин. Найдите среднюю скорость автомобиля в км/ч.
"""

Task.FUNCTION = """
import sys
t = list(map(float, sys.stdin.read().split()))
s1, t1, s2, t2, s3, t3 = t
print((s1 + s2 + s3) / ((t1 + t2 + t3) / 60))
"""
