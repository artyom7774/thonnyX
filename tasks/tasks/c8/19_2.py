import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["0", "1", "10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(0, 100)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задания для примера 19.5. 1. Запустите программу для разных значений x. 2. Какое максимальное значение x можно ввести? 3. В Python целые числа имеют произвольную точность. Сколько чисел Фибоначчи можно найти теперь без переполнения? 4. Измените программу так, чтобы она выводила число Фибоначчи по введённому номеру.
"""

Task.FUNCTION = """
n = int(input())
a, b = 0, 1
for _ in range(n):
    a, b = b, a + b
print(a)
"""
