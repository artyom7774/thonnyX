import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\n2 5 3\n2\n4 4", "1\n10\n2\n2 2", "2\n3 3\n2\n3 3"]

    @staticmethod
    def rtest():
        return [f"{n1}\n" + " ".join(str(random.randint(2, 10)) for _ in range(n1)) + f"\n{n2}\n" + " ".join(str(random.randint(2, 10)) for _ in range(n2)) for n1, n2 in [(random.randint(1, 5), random.randint(1, 5)) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Во время хоккейного матча были удалены игроки обеих команд. Для каждого удаленного игрока известно время его отсутствия на поле. Определите, какая команда провела больше времени на скамейке штрафников.
"""

Task.FUNCTION = """
n1 = int(input())
t1 = list(map(int, input().split()))
n2 = int(input())
t2 = list(map(int, input().split()))
s1, s2 = sum(t1), sum(t2)
print("первая" if s1 > s2 else "вторая" if s2 > s1 else "равны")
"""
