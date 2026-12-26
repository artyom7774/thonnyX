import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["арбуз апельсин банан", "Анна и алла", "кот пёс"]

    @staticmethod
    def rtest():
        return [" ".join(random.choice(["арбуз", "апельсин", "банан", "Анна", "алла", "кот"]) for _ in range(random.randint(1, 8))) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, определяющую, сколько слов в тексте начинаются с буквы «а».
"""

Task.FUNCTION = """
s = input()
print(sum(1 for w in s.split() if w.lower().startswith("а")))
"""
