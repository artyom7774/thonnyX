import random


class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        j = random.randint(2, 8)

        map[[j, 2]].wall[3] = True
        map[[j, 2]].finish = True
        map[[0, 2]].start = True
