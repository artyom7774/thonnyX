import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10", "100", "2000"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 3000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задания для примера 19.7. 1. Замените в решении задачи цикл for на цикл while. 2. Выполните программу для m = 2000. Почему в ответе получается сумма = nan? Какие изменения нужно внести в программу для получения результата? Найдите значение для m = 2000, m = 10 000.
"""

Task.FUNCTION = """
m = int(input())
s = 0.0
i = 1
while i <= m:
    s += 1.0 / (i * i)
    i += 1
print(s)
"""
