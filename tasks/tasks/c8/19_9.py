import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1", "2", "3"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 3)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задание для примера 19.9. Замените цикл for на цикл while в решении задачи. В качестве условия в цикле while можно использовать следующее: x <= 3.
"""

Task.FUNCTION = """
x = int(input())
s = 0
while x <= 3:
    s += x
    x += 1
print(s)
"""
