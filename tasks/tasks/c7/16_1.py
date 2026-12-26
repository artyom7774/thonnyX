import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["1234", "1000", "999"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Вася написал программу, которая переводит длину из метров в километры и метры. Но он не может решить, где использовать //, а где %. Помогите ему: в выражениях k = d ... 1000 и m = d ... 1000 вставьте нужные операции и исправьте программу. Программа должна запрашивать d = int(input('Введите d = ')) и выводить результат в виде «d м = k км m м».
"""

Task.FUNCTION = """
d = int(input())
k = d // 1000
m = d % 1000
print(d, "м =", k, "км", m, "м")
"""
