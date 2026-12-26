import random

_dl = random.randint(8, 20)


class Task:
    geometry = [_dl, 9]

    @staticmethod
    def generator(map):
        row = 0
        col = 0

        for i in range(4):
            for j in range(_dl - 1):
                map[[col, row]].wall[2] = True
                col += 1
            row += 1
            for j in range(_dl - 1):
                map[[col, row]].wall[2] = True
                col -= 1
            row += 1

        map[[0, 8]].finish = True
        map[[0, 0]].start = True
