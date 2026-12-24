import random


class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        i = random.randint(2, 8)
        l = random.randint(1, 8)

        for col in range(1, 1 + l):
            map[[col, i]].wall[2] = True

        map[[1 + l, i]].finish = True
        map[[1, i]].start = True
