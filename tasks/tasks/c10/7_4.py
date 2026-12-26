import random


class Task:
    RTEST = 0
    CTEST = 3

    @staticmethod
    def ctest():
        return ["4\nИван Иванов\nПётр Петров\nАнна Сидорова\nОлег Смирнов\nПётр Петров\nОлег Смирнов", "3\nA B\nC D\nE F\nA B\nE F", "2\nX Y\nZ W\nX Y\nZ W"]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Массив содержит имена и фамилии учеников класса. Двое учеников выбыли из класса. Их количество известно. Исключите данные этих учеников из массива.
"""

Task.FUNCTION = """
n = int(input())
a = [input().strip() for _ in range(n)]
gone = {input().strip(), input().strip()}
print(*[v for v in a if v not in gone], sep="\\n")
"""
