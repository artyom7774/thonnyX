import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3 4 4 3", "1 2 3 4", "0 2 2 0"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-10, 10)} {random.randint(-10, 10)} {random.randint(-10, 10)} {random.randint(-10, 10)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Добавьте в программу из примера 16.3 проверку корректности исходных данных: координаты домов должны быть такими, чтобы расстояния до школы были разными. Если расстояния одинаковые, выведите сообщение «Координаты введены неверно», а если разные — выведите ответ.
"""

Task.FUNCTION = """
x1, y1, x2, y2 = map(int, input().split())
d1 = x1 * x1 + y1 * y1
d2 = x2 * x2 + y2 * y2
if d1 == d2:
    print("Координаты введены неверно")
else:
    print(d1, d2)
"""
