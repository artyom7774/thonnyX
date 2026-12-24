import random


class Task:
    geometry = [20, 10]

    @staticmethod
    def generator(map):
        l = random.randint(5, 12)
        i = random.randint(2, 6)
        j = random.randint(0, 5)

        for col in range(j, j + l):
            k = random.randint(0, 1)
            if k == 0:
                map[[col, i]].wall[2] = True
            else:
                map[[col, i]].wall[0] = True

        map[[j + l, i]].finish = True
        map[[j, i]].start = True
