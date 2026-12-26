import random

_ld = random.randint(5, 20)


class Task:
    geometry = [_ld, 3]

    @staticmethod
    def generator(map):
        k = random.randint(2, _ld - 1)

        map[[k, 1]].wall[3] = True
        map[[k, 1]].finish = True
        map[[0, 1]].start = True

        for i in range(1, k + 1):
            x = random.randint(0, 1)
            if x == 1:
                map[[i, 1]].color = 1
                x = random.randint(0, 2)
                if x == 1:
                    map[[i, 1]].wall[0] = True
                    map[[i, 1]].wall[2] = True
                elif x == 0:
                    map[[i, 1]].wall[2] = True
                else:
                    map[[i, 1]].wall[0] = True
