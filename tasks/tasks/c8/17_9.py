import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["100", "75.5", "240"]

    @staticmethod
    def rtest():
        return [f"{random.randint(50, 500)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
В магазине продаются конфеты в упаковках по 0,1 кг, 0,2 кг, ..., 0,9 кг, 1 кг. Известно, что 1 кг конфет стоит x рублей. Выведите цены каждой упаковки в виде: «Стоимость 0,1 кг конфет — ... р.»; «Стоимость 0,2 кг конфет — ... р.»; ...
"""

Task.FUNCTION = """
x = float(input())
for i in range(1, 11):
    w = i / 10
    print(f"Стоимость {w:.1f} кг конфет — {x * w:.2f} р.")
"""
