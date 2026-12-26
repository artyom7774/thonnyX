import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3", "4", "0"]

    @staticmethod
    def rtest():
        return [f"{random.randint(0, 999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Сформулируйте и реализуйте обратную задачу для примера 15.2: для всех случаев, в которых исходная задача возвращала True, программа должна возвращать False, и наоборот — для всех случаев, в которых исходная задача возвращала False, программа должна возвращать True. Реализуйте на Python.
"""

Task.FUNCTION = """
x = int(input())
print(x % 2 == 0)
"""
