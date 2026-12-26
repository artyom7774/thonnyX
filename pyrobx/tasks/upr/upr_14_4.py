import random

_dl = random.randint(2, 10)


class Task:
    geometry = [_dl, _dl]

    @staticmethod
    def generator(map):
        map[[_dl - 1, _dl - 1]].finish = True
        map[[0, 0]].start = True
