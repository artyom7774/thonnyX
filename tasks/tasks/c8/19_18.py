import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5", "10", "3.5"]

    @staticmethod
    def rtest():
        return [f"{random.uniform(1, 15):.2f}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
В 1626 году индейцы продали остров Манхэттен за 20 долларов. Если бы эти деньги были размещены на банковском счёте и годовой темп роста составил бы x %, какова была бы стоимость капитала в этом году? Напишите программу, которая ответит на этот вопрос.
"""

Task.FUNCTION = """
x = float(input())
print(round(20 * (1 + x / 100) ** (2026 - 1626), 2))
"""
