import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["array yellow", "apple auto", "рыба акация"]

    @staticmethod
    def rtest():
        return [f"{random.choice(['array', 'apple', 'рыба', 'стол'])} {random.choice(['yellow', 'auto', 'акация', 'лампа'])}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Даны два слова. Верно ли, что одно из слов начинается на ту же букву, на которую заканчивается другое? (Первая буква одного из слов может быть заглавной.) Если да, выведите букву, иначе — соответствующее сообщение. 1. Проверьте правильность работы программы на примерах: «array» и «yellow», «apple» и «auto», «рыба» и «акация». 2. Добавьте в таблицу два своих примера. 3*. Если ответ «правильно», определите, относятся ли буквы к одному регистру.
"""

Task.FUNCTION = """
w1, w2 = input().split()
a, b = w1.lower(), w2.lower()
if a[0] == b[-1]:
    print(w1[0])
elif b[0] == a[-1]:
    print(w2[0])
else:
    print("неправильно")
"""
