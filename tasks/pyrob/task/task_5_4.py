import random


class Task:
    geometry = [15, 15]

    @staticmethod
    def generator(map):
        l = random.randint(5, 13)
        i = random.randint(2, 8)

        for col in range(l):
            map[[col, i]].wall[2] = True

        map[[0, i + 1]].finish = True
        map[[0, 0]].start = True
