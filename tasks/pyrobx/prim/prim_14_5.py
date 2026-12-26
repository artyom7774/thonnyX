import random

_dl = random.randint(5, 20)


class Task:
    geometry = [_dl, 3]

    @staticmethod
    def generator(map):
        k = random.randint(0, _dl - 1)

        map[[0, 0]].start = True
        map[[k, 1]].finish = True
        map[[k, 1]].color = 1
        map[[k, 1]].wall[2] = True
        map[[k, 1]].wall[1] = True
        map[[k, 1]].wall[3] = True

        for i in range(k):
            map[[i, 0]].wall[2] = True

        for i in range(k + 1, _dl):
            map[[i, 0]].wall[2] = True
