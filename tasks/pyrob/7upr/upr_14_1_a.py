import random

_dl = random.randint(5, 20)


class Task:
    geometry = [_dl, 3]

    @staticmethod
    def generator(map):
        k = random.randint(0, _dl - 1)

        map[[k, 1]].finish = True
        map[[k, 1]].color = 1

        for i in range(k):
            map[[i, 1]].wall[2] = True

        map[[0, 1]].start = True
