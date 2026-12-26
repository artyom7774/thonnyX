import random

_dl = random.randint(5, 15)


class Task:
    geometry = [_dl + 1, _dl]

    @staticmethod
    def generator(map):
        for i in range(_dl):
            for j in range(i + 1):
                map[[j, i]].color = 1

        map[[0, 0]].finish = True
        map[[_dl - 1, _dl - 1]].start = True
