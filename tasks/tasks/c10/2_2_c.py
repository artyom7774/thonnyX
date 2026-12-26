import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["5637", "10", "100"]

    @staticmethod
    def rtest():
        return [f"{random.randint(1, 10000)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Определите, что делает алгоритм, и реализуйте его на Python.
3. Basic: INPUT X; L = 0; M = 0; WHILE X > 0; M = M + 1; IF X MOD 3 <> 0 THEN L = L + 1; END IF; X = X \\ 3; WEND; PRINT L; PRINT M. Для значения 5637 программа выводит 6 и 8.
"""

Task.FUNCTION = """
x = int(input())
L = M = 0
while x > 0:
    M += 1
    if x % 3 != 0:
        L += 1
    x //= 3
print(L, M)
"""
