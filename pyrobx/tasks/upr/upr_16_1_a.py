import random

_dl = random.randint(9, 15)


class Task:
    geometry = [_dl, 9]

    @staticmethod
    def generator(map):
        k = random.randint(3, _dl - 2)
        d = random.randint(1, 6)

        map[[k, d + 1]].finish = True
        map[[k, 1]].start = True

        for i in range(d):
            map[[k, i + 1]].wall[1] = True
            map[[k, i + 1]].color = 1
