import random


class Task:
    geometry = [11, 11]

    @staticmethod
    def generator(map):
        i = random.randint(4, 8)

        row = i
        col = 1
        map[[col, row]].wall[1] = True

        for k in range(1, 10):
            map[[col, row]].wall[0] = True
            map[[col, row]].wall[2] = True
            col += 1

        map[[0, 0]].finish = True
        map[[5, i]].start = True
