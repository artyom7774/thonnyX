import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "1", "8"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 30)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Используя программы примеров 3.19 или 3.20, задайте массив из n случайных чисел из интервала [–10; 10]. Выведите: первый элемент; последний элемент; элемент, стоящий посередине.
"""

Task.FUNCTION = """
import random
n = int(input())
a = [random.randint(-10, 10) for _ in range(n)]
print(a[0])
print(a[-1])
print(a[len(a) // 2])
"""
