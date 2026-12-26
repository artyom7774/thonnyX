import random


class Task:
    RTEST = 0
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\n10\nСтрана1 100 50\nСтрана2 20 100\nСтрана3 100 20", "2\n50\nA 10 100\nB 10 10", "3\n10\nX 100 200\nY 20 30\nZ 10 5"]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
В упражнении 4 добавьте возможность вводить и выводить названия стран.
"""

Task.FUNCTION = """
n = int(input())
x = float(input())
for i in range(1, n + 1):
    name, area, pop = input().split()
    if float(pop) / float(area) > x:
        print(name)
"""
