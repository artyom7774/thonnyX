import random


class Task:
    geometry = [5, 5]

    @staticmethod
    def generator(map):
        x = random.randint(0, 1)
        if x == 1:
            k1 = random.randint(0, 4)
        else:
            k1 = 0
        k2 = random.randint(0, 4)

        if k2 != 0:
            map[[k2 - 1, k1]].finish = True
            map[[k2 - 1, k1]].color = 1
        else:
            map[[k2, k1]].finish = True

        map[[k2, k1]].start = True
