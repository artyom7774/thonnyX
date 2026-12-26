import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n10 25 15 25 5", "3\n100 200 150", "4\n5 5 5 5"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(100, 100000)) for _ in range(n)) for n in [random.randint(1, 12) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Массив хранит информацию о цене автомобилей. Определите стоимость самого дорогого автомобиля и его номер в массиве. Если таких машин несколько, то выведите все номера.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(float, input().split()))
m = max(a)
print(m)
print(*[i for i, v in enumerate(a, 1) if v == m])
"""
