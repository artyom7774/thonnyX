import random


class Task:
    geometry = [5, 5]

    @staticmethod
    def generator(map):
        k1 = random.randint(1, 3)
        k2 = random.randint(1, 3)

        map[[k2, k1]].start = True

        x = random.randint(0, 1)
        if x == 1:
            map[[k2, k1]].wall[2] = True

        y = random.randint(0, 1)
        if y == 1:
            map[[k2, k1]].wall[0] = True

        if x == 1 or y == 1:
            map[[k2, k1]].finish = True
            map[[k2, k1]].color = 1
        else:
            map[[k2 - 1, k1]].finish = True
