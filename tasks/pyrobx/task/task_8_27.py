import random


class Task:
    geometry = [11, 11]

    @staticmethod
    def generator(map):
        i = random.randint(3, 8)
        dj = 1 if random.randint(0, 1) == 0 else -1

        map[[5, i]].color = 2
        map[[5 + dj, i]].color = 2
        map[[5 + dj, i]].finish = True
        map[[5, 10]].start = True
