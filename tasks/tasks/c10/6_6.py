import random


class Task:
    RTEST = 0
    CTEST = 3

    @staticmethod
    def ctest():
        return ["4\nМама\nпапа\nДом\nАбракадабра", "3\nкот\nпёс\nлес", "2\nАнна\nАла"]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Дан массив слов. Найдите в нем самое короткое слово, начинающееся с заглавной буквы.
"""

Task.FUNCTION = """
n = int(input())
words = [input().strip() for _ in range(n)]
cands = [w for w in words if w[:1].isupper()]
print(min(cands, key=len) if cands else "нет")
"""
