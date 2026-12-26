import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1236", "1245", "999"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 999999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дано натуральное число n. Выведите номера разрядов, в которых стоят цифры, кратные 3, или сообщение о том, что таких цифр нет.
"""

Task.FUNCTION = """
n = int(input())
pos = [i for i, d in enumerate(str(n)[::-1], 1) if int(d) % 3 == 0]
if pos:
    print(*pos)
else:
    print("таких цифр нет")
"""
