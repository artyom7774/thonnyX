import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10", "20000", "1000000"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 5000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Найдите сумму первых m элементов последовательности. Число m вводится. Элементы последовательности задаются формулой aₙ = 1 / n³. 1. Насколько большим должно быть значение m, чтобы программа выдала ответ «сумма = inf»? Почему так произошло? 2. Какие изменения нужно внести в программу для получения правильного результата? 3. Замените в решении задачи цикл for на цикл while. Найдите сумму для m = 20 000, m = 1 000 000.
"""

Task.FUNCTION = """
m = int(input())
s = 0.0
i = 1
while i <= m:
    s += 1.0 / (i * i * i)
    i += 1
print(s)
"""
