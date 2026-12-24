import random

_m = random.randint(20, 40)


class Task:
    geometry = [_m, 3]

    @staticmethod
    def generator(map):
        cells = list(range(1, _m))
        random.shuffle(cells)
        cells = sorted(cells[:random.randint(7, _m - 5)])

        for k, i in enumerate(cells):
            map[[i, 1]].color = 2
            if k == 4:
                map[[i, 1]].finish = True

        map[[0, 1]].start = True
