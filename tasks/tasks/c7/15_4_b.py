import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["70", "50", "100"]

    @staticmethod
    def rtest():
        return [f"{random.randint(30, 150)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для решения химической задачи.
2. Масса атома кислорода равна 26,56·10⁻²⁷ кг (в Python это число записывается как 26.56 * 10 ** -27). Сколько атомов кислорода содержится в вашем теле?
"""

Task.FUNCTION = """
m = float(input())
o = m * 65 / 100
print(o / 26.56e-27)
"""
