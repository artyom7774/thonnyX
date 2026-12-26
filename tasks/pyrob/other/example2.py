import random

_m = random.randint(5, 10)
_n = random.randint(5, 10)


class Task:
    geometry = [_n, _m]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[_n - 1, _m - 1]].finish = True
