import random

_dl = random.randint(12, 20)


class Task:
    geometry = [_dl, _dl]

    @staticmethod
    def generator(map):
        k1 = random.randint(1, _dl - 7)
        k2 = random.randint(k1 + 3, _dl - 3)
        r1 = random.randint(1, _dl - 3)
        r2 = random.randint(1, _dl - 3)

        map[[_dl - 1, _dl - 1]].finish = True
        map[[0, _dl - 1]].start = True

        for i in range(_dl - 1, r1 - 1, -1):
            if i != r1:
                map[[k1, i]].wall[1] = True
            map[[k1, i]].color = 1
            map[[k1 - 1, i]].color = 1

        for i in range(_dl - 1, r2 - 1, -1):
            if i != r2:
                map[[k2, i]].wall[1] = True
            map[[k2, i]].color = 1
            map[[k2 - 1, i]].color = 1
