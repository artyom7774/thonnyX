import random

_dl = random.randint(5, 20)


class Task:
    geometry = [_dl, 1]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[_dl - 1, 0]].finish = True

        for i in range(_dl):
            map[[i, 0]].color = 1
