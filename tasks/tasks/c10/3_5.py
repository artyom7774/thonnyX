import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\nИванов\nПетров\nСидоров\n2", "4\nА\nБ\nВ\nГ\n4", "1\nСмирнов\n1"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + "\n".join(random.choice(['Иванов', 'Петров', 'Сидоров', 'Смирнов']) for _ in range(n)) + f"\n{random.randint(1, n)}" for n in [random.randint(1, 8) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Для массива, описанного в примере 3.2, введите данные с клавиатуры. Введите номер студента. Узнайте его фамилию.
"""

Task.FUNCTION = """
n = int(input())
names = [input().strip() for _ in range(n)]
i = int(input())
print(names[i - 1])
"""
