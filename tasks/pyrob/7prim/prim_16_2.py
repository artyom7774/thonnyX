import random


class Task:
    geometry = [20, 10]

    @staticmethod
    def generator(map):
        k = random.randint(3, 16)

        row = 9
        col = k
        h = random.randint(3, 7)
        for i in range(h):
            map[[col, row]].wall[3] = True
            map[[col, row]].wall[1] = True
            row -= 1

        x = random.randint(0, 1)
        if x == 0:
            map[[col, row]].wall[3] = True
            map[[col, row]].wall[0] = True
            col -= 1
            w = random.randint(1, k - 2)
            for i in range(w):
                map[[col, row]].wall[0] = True
                map[[col, row]].wall[2] = True
                col -= 1
            map[[col, row]].wall[1] = True
            map[[col, row]].wall[0] = True
            map[[col, row]].wall[2] = True
        else:
            map[[col, row]].wall[1] = True
            map[[col, row]].wall[0] = True
            w = random.randint(1, 20 - k - 3)
            col += 1
            for i in range(w):
                map[[col, row]].wall[0] = True
                map[[col, row]].wall[2] = True
                col += 1
            map[[col, row]].wall[3] = True
            map[[col, row]].wall[0] = True
            map[[col, row]].wall[2] = True

        map[[col, row]].finish = True
        map[[k, 9]].start = True
