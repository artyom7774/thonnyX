import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\nкот\nпёс\nдом", "2\nодин\nдва", "4\na\nb\nc\nd"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + "\n".join(random.choice(['кот', 'пёс', 'дом', 'лес', 'мир']) for _ in range(n)) for n in [random.randint(1, 6) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Введите массив из n строк с клавиатуры. Выведите элементы массива в обратном порядке.
"""

Task.FUNCTION = """
n = int(input())
a = [input() for _ in range(n)]
print(*a[::-1], sep="\\n")
"""
