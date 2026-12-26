import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["10 0 1", "10 5 3", "100 20 10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 100)} {random.randint(1, 100)} {random.randint(1, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Есть два сосуда. В первом содержится C1 л воды, во втором — C2 л воды. Половину воды переливают из первого сосуда во второй, а затем половину воды переливают из второго в первый (одно переливание) и так далее. Напишите программу, определяющую, сколько воды будет в каждом из сосудов после k переливаний.
"""

Task.FUNCTION = """
c1, c2, k = map(float, input().split())
k = int(k)
for _ in range(k):
    h = c1 / 2
    c1 -= h
    c2 += h
    h = c2 / 2
    c2 -= h
    c1 += h
print(c1, c2)
"""
