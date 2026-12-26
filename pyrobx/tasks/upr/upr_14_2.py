import random

_dl = random.randint(2, 10)


class Task:
    geometry = [_dl * 2 + 1, 2]

    @staticmethod
    def generator(map):
        map[[_dl * 2, 0]].finish = True
        map[[0, 0]].start = True

        for i in range(0, _dl * 2, 2):
            map[[i, 0]].color = 1
            map[[i + 1, 1]].color = 1
