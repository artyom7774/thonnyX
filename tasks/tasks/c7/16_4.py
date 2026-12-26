import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["38400", "4000", "100000"]

    @staticmethod
    def rtest():
        return [f"{random.randint(0, 200000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Для старорусской системы веса известны следующие соотношения: 1 берковец = 10 пудов = 400 фунтов = 38 400 золотников. Напишите программу, которая переводит массу, заданную в золотниках, в фунты, пуды и берковцы.
"""

Task.FUNCTION = """
z = int(input())
b = z // 38400
r = z % 38400
p = r // 3840
r = r % 3840
f = r // 96
print(b, p, f)
"""
