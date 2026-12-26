import random

_m = random.randint(15, 20)
_n = random.randint(15, 20)


class Task:
    geometry = [_n, _m]

    @staticmethod
    def generator(map):
        for i in range(_m - 1):
            if random.randint(0, 1) == 0:
                continue

            k = random.randint(1, _n - 2)
            for j in range(_n):
                if j != k:
                    map[[j, i]].wall[2] = True

        map[[0, _m - 1]].finish = True
        map[[_n - 1, 0]].start = True
