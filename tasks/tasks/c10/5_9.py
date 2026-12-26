import random


class Task:
    RTEST = 0
    CTEST = 3

    @staticmethod
    def ctest():
        return ["3\nАнна и Иван\nмама мыла раму\nУтка ест апельсин", "2\nарбуз апельсин\nкот", "1\nОля"]

    @staticmethod
    def rtest():
        return []


Task.INFORMATION = """
Дан одномерный массив из N строк. Каждая строка представляет собой предложение, состоящее из слов, разделенных пробелами. Найдите и выведите предложения, в которых слова начинаются с гласной (строчной или прописной).
"""

Task.FUNCTION = """
n = int(input())
vowels = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
for _ in range(n):
    s = input().strip()
    words = s.split()
    if words and all(w[0] in vowels for w in words):
        print(s)
"""
