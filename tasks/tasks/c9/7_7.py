import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["Иванов\n7\nГимназия №1", "Петрова\n9\nСШ №3", "Сидоров\n11\nЛицей"]

    @staticmethod
    def rtest():
        return [f"{random.choice(['Иванов', 'Петрова', 'Сидоров'])}\n{random.randint(6, 11)}\n{random.choice(['Гимназия №1', 'СШ №3', 'Лицей'])}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для решения следующей задачи: пользователь вводит свою фамилию, класс и учебное заведение; программа должна вывести сообщение «Учащийся ... учится в ... классе ГУО ...». Вместо многоточий должны быть выведены соответствующие значения.
"""

Task.FUNCTION = """
surname = input().strip()
cls = input().strip()
school = input().strip()
print(f"Учащийся {surname} учится в {cls} классе ГУО {school}.")
"""
