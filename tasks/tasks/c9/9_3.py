import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["Облако около озера", "ООО", "молоко"]

    @staticmethod
    def rtest():
        return [random.choice(["Облако около озера", "ООО", "молоко", "Окно и озеро", "Оля"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу, которая будет определять, каких букв больше в строке русского текста: «о» или «О» (см. пример 9.3).
"""

Task.FUNCTION = """
s = input()
lo = s.count("о")
up = s.count("О")
print(lo, up)
print("строчных больше" if lo > up else "прописных больше" if up > lo else "одинаково")
"""
