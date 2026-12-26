import random

_n = random.randint(20, 30)


class Task:
    geometry = [_n, 3]

    @staticmethod
    def generator(map):
        for j in range(_n):
            map[[j, 1]].wall[2] = True
            if random.randint(0, 1) == 0:
                map[[j, 1]].wall[0] = True
            else:
                map[[j, 1]].color = 1

        map[[_n - 1, 1]].finish = True
        map[[0, 1]].start = True
