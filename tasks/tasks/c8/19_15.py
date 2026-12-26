import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["23452", "56", "7"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 999999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дано натуральное число. Напишите программу, которая для числа с нечётным количеством цифр выводит цифру в средней позиции, а если количество цифр чётное — выводит соответствующее сообщение. Например, для числа 23 452 ответом будет 4, а для числа 56 — сообщение «Число содержит чётное количество цифр».
"""

Task.FUNCTION = """
n = input().strip()
if len(n) % 2 == 1:
    print(n[len(n) // 2])
else:
    print("Число содержит чётное количество цифр")
"""
