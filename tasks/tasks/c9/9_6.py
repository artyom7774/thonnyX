import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["кот корова собака", "Книга кукла", "дом лес"]

    @staticmethod
    def rtest():
        return [" ".join(random.choice(["кот", "корова", "собака", "Книга", "дом"]) for _ in range(random.randint(1, 8))) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, определяющую, какой процент слов в тексте начинается с буквы «к». (Слово может начинаться как с прописной, так и со строчной буквы.)
"""

Task.FUNCTION = """
s = input()
words = s.split()
print(round(sum(1 for w in words if w.lower().startswith("к")) / len(words) * 100, 2))
"""
