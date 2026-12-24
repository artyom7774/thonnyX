import random


class Task:
    geometry = [11, 11]

    @staticmethod
    def generator(map):
        a = random.randint(1, 7)
        b = random.randint(1, 3)
        c = 1 if random.randint(0, 1) else -1

        row = 10
        col = 5

        for i in range(a):
            map[[col, row]].wall[1] = True
            map[[col, row]].wall[3] = True
            row -= 1

        if c == 1:
            map[[col, row]].wall[1] = True
            map[[col, row]].wall[0] = True
        else:
            map[[col, row]].wall[3] = True
            map[[col, row]].wall[0] = True

        for i in range(b):
            if c == 1:
                col += 1
            else:
                col -= 1
            map[[col, row]].wall[0] = True
            map[[col, row]].wall[2] = True

        if c == -1:
            map[[col, row]].wall[1] = True
        else:
            map[[col, row]].wall[3] = True

        map[[col, row]].finish = True
        map[[5, 10]].start = True
