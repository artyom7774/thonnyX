class Task:
    geometry = [4, 2]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[3, 0]].finish = True
        map[[0, 0]].color = 1
        map[[1, 0]].color = 1
        map[[2, 0]].color = 1
        map[[3, 0]].color = 1
        map[[0, 1]].color = 1
        map[[1, 1]].color = 1
        map[[2, 1]].color = 1
        map[[3, 1]].color = 1
        map[[0, 0]].wall = [True, True, False, True]
        map[[2, 0]].wall = [True, False, False, True]
        map[[1, 1]].wall = [False, False, True, True]
