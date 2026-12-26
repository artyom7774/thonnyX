import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["6\n153 370 371 407 123 1634", "4\n1 2 3 4", "5\n153 407 9474 0 10"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.choice([153, 370, 371, 407, 1634, 9474, random.randint(1, 999)])) for _ in range(n)) for n in [random.randint(1, 15) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
В линейном массиве найдите и выведите все числа Армстронга. (Число Армстронга — это число, равное сумме своих цифр, возведённых в степень, равную количеству цифр в числе. Например, 371 = 3³ + 7³ + 1³ = 27 + 343 + 1.) Запишите, сколько чисел получилось.
"""

Task.FUNCTION = """
def armstrong(v):
    s = str(v)
    return sum(int(d) ** len(s) for d in s) == v


n = int(input())
a = list(map(int, input().split()))
res = [v for v in a if armstrong(v)]
print(*res)
print(len(res))
"""
