import random


class Task:
    geometry = [7, 7]

    @staticmethod
    def generator(map):
        k = random.randint(0, 1)

        map[[4, 3]].finish = True
        map[[4, 3]].color = 1
        map[[2, 3]].start = True

        if k == 1:
            for i in range(3):
                map[[3, i]].wall[1] = True
            map[[3, 3]].wall[3] = True
            map[[3, 3]].wall[0] = True
        else:
            for i in range(3):
                map[[3, i + 4]].wall[1] = True
            map[[3, 3]].wall[3] = True
            map[[3, 3]].wall[2] = True
