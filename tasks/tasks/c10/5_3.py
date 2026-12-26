import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\nИван 170\nПётр 180\nАнна 160", "4\nA 150\nB 190\nC 170\nD 160", "2\nX 160\nY 180"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + "\n".join(f"{random.choice(['Иван', 'Пётр', 'Анна', 'Мария'])}_{i} {random.randint(150, 190)}" for i in range(n)) for n in [random.randint(1, 8) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Приведены имена и рост учеников 10 класса. Назовите имена учеников, чей рост меньше среднего роста в классе.
"""

Task.FUNCTION = """
n = int(input())
people = []

# Считываем имена и рост, сохраняя их парами
for _ in range(n):
    name, height = input().split()
    people.append((name, float(height)))

# Вычисляем средний рост
total_height = sum(height for name, height in people)
average_height = total_height / n

# Выводим имена тех, чей рост меньше среднего
for name, height in people:
    if height < average_height:
        print(name)
"""
