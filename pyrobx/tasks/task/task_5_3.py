import random


class Task:
    geometry = [20, 10]

    @staticmethod
    def generator(map):
        j = random.randint(2, 6)
        l = random.randint(5, 10)
        i = random.randint(2, 8)

        for col in range(j, j + l + 1):
            map[[col, i]].wall[2] = True

        map[[j + l + 1, i]].finish = True
        map[[1, i]].start = True
