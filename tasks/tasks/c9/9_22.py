import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["мама папа шалаш кот", "Анна Ала дом", "один два"]

    @staticmethod
    def rtest():
        return [" ".join(random.choice(["мама", "папа", "шалаш", "Анна", "кот", "дом"]) for _ in range(random.randint(1, 8))) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Добавьте в программу из примера 9.11 подсчёт количества выведенных палиндромов.
"""

Task.FUNCTION = """
words = input().split()
pal = [w for w in words if w.lower() == w.lower()[::-1]]
print(len(pal))
"""
