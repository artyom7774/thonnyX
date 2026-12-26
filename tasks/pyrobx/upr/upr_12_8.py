class Task:
    geometry = [4, 3]

    @staticmethod
    def generator(map):
        map[[0, 2]].start = True
        map[[3, 2]].finish = True
        map[[1, 2]].color = 1
        map[[2, 2]].color = 1
        map[[3, 2]].color = 1
        map[[0, 1]].wall = [False, True, False, True]
        map[[1, 1]].wall = [False, False, False, True]
        map[[2, 1]].wall = [False, False, False, True]
        map[[0, 2]].wall = [False, True, True, True]
        map[[1, 2]].wall = [False, False, True, True]
        map[[2, 2]].wall = [False, False, True, True]
