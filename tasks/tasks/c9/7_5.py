import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["м", "ж", "x"]

    @staticmethod
    def rtest():
        return [random.choice(["м", "ж", "x", "M"]) for _ in range(Task.RTEST)]


Task.INFORMATION = """
Как выведет приветствие программа из примера 7.7, если при вводе пола пользователь введёт символ, отличный от «м» и «ж»? Внесите в программу изменения так, чтобы в этом случае вместо приветствия выводилось сообщение «Ошибка ввода».
"""

Task.FUNCTION = """
gender = input().strip()
if gender == "м":
    print("Здравствуйте, молодой человек!")
elif gender == "ж":
    print("Здравствуйте, девушка!")
else:
    print("Ошибка ввода")
"""
