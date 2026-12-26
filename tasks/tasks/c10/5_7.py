import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5\n11 13 24 31 7", "4\n2 3 5 7", "6\n10 12 22 32 41 53"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + " ".join(str(random.randint(2, 200)) for _ in range(n)) for n in [random.randint(1, 12) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
В линейном массиве найдите и выведите все простые числа с нечётной суммой цифр. Запишите, сколько чисел получилось.
"""

Task.FUNCTION = """
def is_prime(v):
    if v < 2:
        return False
    d = 2
    while d * d <= v:
        if v % d == 0:
            return False
        d += 1
    return True


n = int(input())
a = list(map(int, input().split()))
res = [v for v in a if is_prime(v) and sum(map(int, str(v))) % 2 != 0]
print(*res)
print(len(res))
"""
