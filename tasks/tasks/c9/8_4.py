import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["Алена", "школа", "Интернет"]

    @staticmethod
    def rtest():
        return [random.choice(["Алена", "школа", "Интернет", "МАМА", "папа"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Измените программу из примера 8.4 так, чтобы строчные и прописные буквы анализировались программой одинаково (например, для слова «Алена» ответ должен быть таким: «Последний символ - а, символ встретился на месте 1»).
"""

Task.FUNCTION = """
w = input().strip()
ch = w[-1].lower()
pos = next(i + 1 for i, c in enumerate(w) if c.lower() == ch)
print(f"Последний символ - {ch}, символ встретился на месте {pos}")
"""
