import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["мама мыла раму мама\nмама\nпапа", "один два один\nодин\nтри", "без замен\nX\nY"]

    @staticmethod
    def rtest():
        return [f"{random.choice(['мама', 'папа', 'кот'])} {random.choice(['мыла', 'рыбу', 'раму'])} {random.choice(['мама', 'папа', 'кот'])}\nрис\nсуп" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Напишите программу для решения задачи. В заданном тексте заменить все слова А1 на слова А2 (слова в тексте разделены пробелами, слова А1 и А2 вводятся).
"""

Task.FUNCTION = """
text = input()
a1 = input().strip()
a2 = input().strip()
print(" ".join(a2 if w == a1 else w for w in text.split()))
"""
