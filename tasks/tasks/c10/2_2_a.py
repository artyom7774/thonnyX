import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["энергетика", "программирование", "информатика"]

    @staticmethod
    def rtest():
        return [random.choice(["энергетика", "программирование", "информатика", "автоматизация"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Определите, что делает алгоритм, и реализуйте его на Python.
1. Алгоритмический язык: ввод a; n := Длина(a); m := 1; b := Извлечь(a, m); нц для i от 7 до n; c := Извлечь(a, i); b := Склеить(b, c); кц; вывод b. Для русского слова «энергетика» программа выводит «этика».
"""

Task.FUNCTION = """
word = input().strip()
print(word[0] + word[6:])
"""
