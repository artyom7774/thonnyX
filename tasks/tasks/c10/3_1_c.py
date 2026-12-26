import random


class Task:
    RTEST = 0
    CTEST = 1

    @staticmethod
    def ctest():
        return [""]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Используя примеры 3.14–3.18, выполните следующие задания.
3. Сгенерируйте массив из 10 случайных чисел и выведите их в строку одно за другим.
"""

Task.FUNCTION = """
import random
for _ in range(10):
    print(random.randint(-50, 50))
"""
