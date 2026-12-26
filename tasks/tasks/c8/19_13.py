import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["12345", "2468", "135"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 999999)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Дано натуральное число n. Определите, каких цифр в числе больше — чётных или нечётных.
"""

Task.FUNCTION = """
n = int(input())
s = str(n)
even = sum(1 for d in s if int(d) % 2 == 0)
odd = len(s) - even
if even > odd:
    print("чётных больше")
elif odd > even:
    print("нечётных больше")
else:
    print("одинаково")
"""
