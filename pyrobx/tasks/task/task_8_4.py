import random

_n = random.randint(20, 30)


class Task:
    geometry = [_n, 3]

    @staticmethod
    def generator(map):
        for j in range(_n):
            case = random.randint(0, 3)

            if case == 0:
                map[[j, 1]].wall[0] = True
            elif case == 1:
                map[[j, 1]].wall[2] = True
            elif case == 2:
                map[[j, 1]].wall[0] = True
                map[[j, 1]].wall[2] = True

            if case == 2:
                map[[j, 1]].color = 1

        map[[_n - 1, 1]].finish = True
        map[[0, 1]].start = True
