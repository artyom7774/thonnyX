import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n1 8 14 20 21", "3\n1 2 3", "1\n49"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(1, 100)) for _ in range(n)) for n in [random.randint(1, 15) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Определите, есть ли в линейном массиве хотя бы один элемент, кратный 7. Если да, выведите его номер.
"""

Task.FUNCTION = """
n = int(input())
a = list(map(int, input().split()))
idx = next((i for i, v in enumerate(a, 1) if v % 7 == 0), None)
print(idx if idx is not None else "нет")
"""
