import random

_l = random.randint(20, 30)


class Task:
    geometry = [_l + 1, 13]

    @staticmethod
    def generator(map):
        l = _l
        corridors = [random.randint(0, 1) for i in range(l)]

        row = 10
        col = 0

        map[[0, 10]].wall[0] = True
        map[[0, 10]].wall[2] = True
        map[[0, 10]].color = 1

        for j in range(l - 1):
            col += 1
            map[[col, row]].wall[2] = True

            if not corridors[j + 1]:
                map[[col, row]].wall[0] = True
                map[[col, row]].color = 1
                continue

            k = random.randint(1, 8)
            for q in range(k):
                row -= 1
                if random.randint(0, 1) == 0:
                    map[[col, row]].color = 2
                else:
                    map[[col, row]].color = 1
                map[[col, row]].wall[1] = True
                map[[col, row]].wall[3] = True

            map[[col, row]].wall[0] = True

            for q in range(k):
                row += 1

        map[[l, 10]].finish = True
        map[[0, 10]].start = True
