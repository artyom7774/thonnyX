import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n3 -2 0 5 -4\n2 10", "4\n1 -1 2 -2\n1 5", "3\n0 0 0\n2 7"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(-10, 10)) for _ in range(n)) + f"\n{random.randint(1, n)} {random.randint(1, 10)}" for n in [random.randint(1, 10) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Дан одномерный массив. Преобразуйте его элементы по следующему правилу: из всех положительных элементов вычтите элемент с номером k, ко всем отрицательным прибавьте введенное число x. Оставьте нулевые элементы без изменений.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(int, input().split()))
k, x = map(int, input().split())
p = a[k - 1]
for i, v in enumerate(a):
    if v > 0:
        a[i] = v - p
    elif v < 0:
        a[i] = v + x
print(*a)
"""
