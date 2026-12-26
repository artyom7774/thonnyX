import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["120", "123", "abc"]

    @staticmethod
    def rtest():
        return [random.choice(["120", "123", "abc", "360", str(random.randint(0, 1000))]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Модифицируйте программу из упражнения 20 так, чтобы она проверяла делимость на 2, 3, 5, 6, 8, 12 (используйте соответствующие признаки делимости).
"""

Task.FUNCTION = """
s = input().strip()
if not s.isdigit():
    print("Не является записью числа")
else:
    n = int(s)
    for k in [2, 3, 5, 6, 8, 12]:
        print(k, "делится" if n % k == 0 else "не делится")
"""
