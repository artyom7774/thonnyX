import random

_dl = random.randint(5, 20)


class Task:
    geometry = [_dl, 3]

    @staticmethod
    def generator(map):
        k = random.randint(0, _dl - 1)

        map[[0, 1]].finish = True
        map[[0, 1]].start = True

        for i in range(1, k):
            map[[i, 1]].color = 1
            map[[i, 1]].wall[2] = True
