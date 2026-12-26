import random


class Task:
    geometry = [5, 5]

    @staticmethod
    def generator(map):
        map[[2, 2]].finish = True

        x = random.randint(0, 3)
        if x == 1:
            map[[1, 2]].color = 1
            map[[1, 2]].wall[1] = True
            map[[2, 1]].color = 1
            map[[2, 1]].wall[0] = True
            map[[3, 2]].color = 1
            map[[3, 2]].wall[3] = True
            map[[2, 3]].color = 1
            map[[2, 3]].wall[2] = True
        else:
            x = random.randint(0, 1)
            if x == 1:
                map[[1, 2]].color = 1
                map[[1, 2]].wall[1] = True
            x = random.randint(0, 1)
            if x == 1:
                map[[2, 1]].color = 1
                map[[2, 1]].wall[0] = True
            x = random.randint(0, 1)
            if x == 1:
                map[[3, 2]].color = 1
                map[[3, 2]].wall[3] = True
            x = random.randint(0, 1)
            if x == 1:
                map[[2, 3]].color = 1
                map[[2, 3]].wall[2] = True

        map[[2, 2]].start = True
        map[[2, 2]].color = 1
