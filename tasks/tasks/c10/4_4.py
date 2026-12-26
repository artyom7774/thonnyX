import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5557", "100", "9973"]

    @staticmethod
    def rtest():
        return [f"{random.randint(2, 10000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Для задачи из примера 4.5 выполните следующую задачу: Введите число 5557. Почему появилась ошибка? Заполните массив констант простыми числами, чтобы программа могла возвращать ответ для чисел меньше 10 000. (Для этого можно использовать саму программу или таблицу простых чисел.)
"""

Task.FUNCTION = """
import math
n = int(input())
x = n
res = []
d = 2
while d * d <= x:
    while x % d == 0:
        res.append(d)
        x //= d
    d += 1
if x > 1:
    res.append(x)
print(*res)
"""
