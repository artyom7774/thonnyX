import random

_dl = random.randint(5, 10)


class Task:
    geometry = [2, _dl * 2 + 1]

    @staticmethod
    def generator(map):
        map[[0, _dl * 2]].finish = True
        map[[0, 0]].start = True

        for i in range(0, _dl * 2, 2):
            map[[0, i]].color = 1
            map[[1, i + 1]].color = 1
