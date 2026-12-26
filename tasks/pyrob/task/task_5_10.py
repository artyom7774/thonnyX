import random

_m = random.randint(5, 10)
_n = random.randint(5, 10)


class Task:
    geometry = [_n, _m]

    @staticmethod
    def generator(map):
        for i in range(_m):
            for j in range(_n):
                map[[j, i]].color = 1

        map[[0, _m - 1]].finish = True
        map[[0, 0]].start = True
