import random


class Task:
    geometry = [7, 7]

    @staticmethod
    def generator(map):
        x = random.randint(0, 1)
        if x == 1:
            k1 = random.randint(0, 6)
        else:
            k1 = 6
        k2 = random.randint(0, 6)

        if k1 != 6:
            map[[k2, k1 + 1]].finish = True
            map[[k2, k1 + 1]].color = 1
        else:
            map[[k2, k1]].finish = True

        map[[k2, k1]].start = True
