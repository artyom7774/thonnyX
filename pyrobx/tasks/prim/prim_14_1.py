class Task:
    geometry = [3, 3]

    @staticmethod
    def generator(map):
        map[[1, 1]].start = True
        map[[1, 1]].finish = True
        map[[1, 1]].color = 2
        map[[1, 1]].wall = [True, True, False, False]
