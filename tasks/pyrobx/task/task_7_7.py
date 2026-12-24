import random

_m = random.randint(20, 40)


class Task:
    geometry = [_m, 3]

    @staticmethod
    def generator(map):
        cells = list(range(1, _m))
        random.shuffle(cells)
        cells = sorted(cells[:random.randint(7, _m - 5)])

        for i in cells:
            map[[i, 1]].color = 2

        col = 0
        c = 0
        while not map[[col, 1]].wall[3]:
            if map[[col, 1]].color == 2:
                c += 1
                if c == 3:
                    break
            else:
                c = 0
            col += 1

        map[[col, 1]].finish = True
        map[[0, 1]].start = True
