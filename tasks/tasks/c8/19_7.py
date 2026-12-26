import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["2 3", "5 2", "3 4"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 10)} {random.randint(0, 10)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Выполните задание для примера 19.8. Измените форму вывода результата так, чтобы результат выводился в виде a**n = S (например, для a = 2, n = 3 должно быть выведено 2**3 = 8).
"""

Task.FUNCTION = """
a, n = map(int, input().split())
print(f"{a}**{n} = {a ** n}")
"""
