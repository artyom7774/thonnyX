import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["ababa\naba", "hello\nll", "test\nxyz"]

    @staticmethod
    def rtest():
        return [f"{random.choice(['ababa', 'hello', 'test', 'aaaa'])}\n{random.choice(['aba', 'll', 'xyz', 'aa'])}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Измените программу примера 8.8 так, чтобы при k = 0 выводилось сообщение «Подстрока не найдена».
"""

Task.FUNCTION = """
text = input().strip()
sub = input().strip()
k = sum(1 for i in range(len(text) - len(sub) + 1) if text[i:i + len(sub)] == sub)
print(k if k > 0 else "Подстрока не найдена")
"""
