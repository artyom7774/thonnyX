import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10 20 30 40 50 60 70", "1 2 3 4 5 6 7", "9 8 7 6 5 4 3"]

    @staticmethod
    def rtest():
        return [" ".join(str(random.randint(-20, 20)) for _ in range(7)) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Используя примеры 3.14–3.18, выполните следующие задания
2. Введите 7 чисел и выведите их в одну строку в обратном порядке.
"""

Task.FUNCTION = """
a = list(map(int, input().split()))
print(*a[::-1])
"""
