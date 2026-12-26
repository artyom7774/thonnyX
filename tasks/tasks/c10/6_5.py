import random


class Task:
    RTEST = 0
    CTEST = 3

    @staticmethod
    def ctest():
        return ["4\nмама\nпапа\nдом\nабракадабра", "3\nкот\nпёс\nлес", "2\nАнна\nАла"]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Дан массив слов. Найдите в нем самое длинное слово, оканчивающееся на букву а.
"""

Task.FUNCTION = """
n = int(input())
words = [input().strip() for _ in range(n)]
cands = [w for w in words if w.lower().endswith("а")]
print(max(cands, key=len) if cands else "нет")
"""
