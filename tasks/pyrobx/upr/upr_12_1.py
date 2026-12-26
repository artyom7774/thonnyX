class Task:
    geometry = [5, 3]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[4, 0]].finish = True
        map[[1, 0]].wall = [True, True, True, False]
        map[[3, 0]].wall = [True, False, True, True]
        map[[2, 1]].wall = [False, True, True, True]
