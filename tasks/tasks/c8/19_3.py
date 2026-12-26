import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["20 3 100 500", "10 5 1 1000", "30 7 200 400"]

    @staticmethod
    def rtest():
        return [f"{random.randint(5, 50)} {random.randint(2, 10)} {random.randint(1, 500)} {random.randint(500, 1000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задания для примера 19.6. 1. Запустите программу несколько раз для одного и того же значения (например, 20). Какое число выпадает чаще всего? Почему? 2. Измените диапазон случайных чисел на [1, 1000] и проверьте, какое число выпадает чаще других для тех же 20 элементов. 3. Измените программу так, чтобы вычислялось количество чисел, кратных введённому числу x. 4. Измените программу так, чтобы можно было посчитать количество чисел из интервала [a; b]; a и b вводятся.
"""

Task.FUNCTION = """
import random
n, x, a, b = map(int, input().split())
nums = [random.randint(1, 1000) for _ in range(n)]
print(sum(1 for v in nums if v % x == 0))
print(sum(1 for v in nums if a <= v <= b))
"""
