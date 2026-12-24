import random

_dl = random.randint(5, 20)


class Task:
    geometry = [_dl, 3]

    @staticmethod
    def generator(map):
        k = random.randint(1, _dl - 2)

        map[[_dl - 1, 0]].finish = True
        map[[0, 0]].start = True

        for i in range(k):
            map[[i, 0]].wall[2] = True
            map[[i, 0]].color = 1

        for i in range(k + 1, _dl):
            map[[i, 0]].wall[2] = True
            map[[i, 0]].color = 1
