import random


class Task:
    geometry = [2, 2]

    @staticmethod
    def generator(map):
        x = random.randint(0, 3)

        if x == 0:
            map[[1, 1]].color = 1
            map[[0, 0]].start = True
            map[[1, 1]].finish = True
        elif x == 1:
            map[[0, 1]].color = 1
            map[[1, 0]].start = True
            map[[0, 1]].finish = True
        elif x == 2:
            map[[1, 0]].color = 1
            map[[0, 1]].start = True
            map[[1, 0]].finish = True
        else:
            map[[0, 0]].color = 1
            map[[1, 1]].start = True
            map[[0, 0]].finish = True
