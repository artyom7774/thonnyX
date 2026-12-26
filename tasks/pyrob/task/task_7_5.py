import random

_m = random.randint(20, 40)


class Task:
    geometry = [_m, 3]

    @staticmethod
    def generator(map):
        col = 1
        d = 0
        _d = 0

        while not map[[col, 1]].wall[3]:
            if _d == 0:
                map[[col, 1]].color = 1
                d += 1
                _d = d
            col += 1
            _d -= 1

        map[[_m - 1, 1]].finish = True
        map[[0, 1]].start = True
