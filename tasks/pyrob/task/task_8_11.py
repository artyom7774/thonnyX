import random

_n = random.randint(20, 30)


class Task:
    geometry = [_n, 5]

    @staticmethod
    def generator(map):
        for j in range(_n):
            case = random.randint(0, 3)

            if case == 0:
                map[[j, 2]].wall[0] = True
            elif case == 1:
                map[[j, 2]].wall[2] = True
            elif case == 2:
                map[[j, 2]].wall[0] = True
                map[[j, 2]].wall[2] = True

            if case not in (0, 2):
                map[[j, 1]].color = 1
            if case not in (1, 2):
                map[[j, 3]].color = 1
            if case == 2:
                map[[j, 2]].color = 1

        map[[_n - 1, 2]].finish = True
        map[[0, 2]].start = True
