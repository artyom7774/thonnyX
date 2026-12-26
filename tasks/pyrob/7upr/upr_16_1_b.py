import random

_dl = random.randint(9, 15)


class Task:
    geometry = [_dl, 3]

    @staticmethod
    def generator(map):
        k = random.randint(3, _dl - 2)

        for i in range(1, k):
            map[[i, 1]].color = 2

        map[[0, 1]].finish = True
        map[[k - 1, 1]].start = True
