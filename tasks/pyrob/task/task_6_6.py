import random


class Task:
    geometry = [20, 13]

    @staticmethod
    def generator(map):
        l = random.randint(10, 15)
        corridors = [random.randint(0, 1) for i in range(l)]

        row = 10
        col = 1
        for i in range(l):
            col += 1
            map[[col, row]].wall[2] = True

            if not corridors[i]:
                map[[col, row]].wall[0] = True
                continue

            k = random.randint(1, 8)
            for j in range(k):
                row -= 1
                map[[col, row]].color = 1
                map[[col, row]].wall[1] = True
                map[[col, row]].wall[3] = True

            map[[col, row]].wall[0] = True

            for j in range(k):
                row += 1

        map[[col, row]].wall[3] = True
        map[[1, 10]].finish = True
        map[[1, 10]].start = True
