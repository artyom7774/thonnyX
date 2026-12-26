import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["4\nИванов 12.5\nПетров 11.8\nСидоров 13.0\nСмирнов 12.1", "3\nA 10\nB 10\nC 12", "2\nX 9\nY 8"]

    @staticmethod
    def rtest():
        return [f"{n}\n" + "\n".join(f"{random.choice(['A', 'B', 'C', 'D'])}_{i} {random.randint(9, 15)}" for i in range(n)) for n in [random.randint(2, 6) for _ in range(Task.RTEST)]]


Task.INFORMATION = """
Для примера 6.5 выполните перечисленные задачи:
 
1. Найдите номер спортсмена, пришедшего к финишу последним.
2. Определить, оказался ли победитель единственным или есть еще один лыжник, завершивший дистанцию с таким же результатом (см. пример 6.6).
3. Добавьте еще один массив. Впишите в него имена спортсменов. Реализуйте пункты 1-3, чтобы отображалась фамилия, а не номер (см. пример 5.10).
"""

Task.FUNCTION = """
n = int(input())
names = []
times = []
for _ in range(n):
    name, t = input().split()
    names.append(name)
    times.append(float(t))
last = max(range(n), key=lambda i: times[i])
best = min(times)
winners = [names[i] for i in range(n) if times[i] == best]
print(names[last])
print(*winners, sep="\\n")
print("единственный" if len(winners) == 1 else "несколько")
"""
