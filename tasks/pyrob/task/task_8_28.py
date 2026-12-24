import random


class Task:
    geometry = [11, 11]

    @staticmethod
    def generator(map):
        i = random.randint(4, 8)
        j = random.randint(1, 9)
        q = random.randint(1, 9)

        row = i
        col = 1
        map[[col, row]].wall[1] = True

        for k in range(1, 10):
            map[[col, row]].wall[2] = True
            if k != j:
                map[[col, row]].wall[0] = True
            col += 1

        map[[col, row]].wall[1] = True
        map[[0, 0]].finish = True
        map[[q, i]].start = True
