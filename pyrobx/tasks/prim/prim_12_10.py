class Task:
    geometry = [7, 4]

    @staticmethod
    def generator(map):
        map[[1, 1]].start = True
        map[[0, 0]].finish = True
        map[[1, 0]].color = 1
        map[[2, 0]].color = 1
        map[[3, 0]].color = 1
        map[[4, 0]].color = 1
        map[[0, 0]].wall = [True, True, True, False]
        map[[1, 0]].wall = [True, False, True, False]
        map[[2, 0]].wall = [True, False, True, False]
        map[[3, 0]].wall = [True, False, True, False]
        map[[4, 0]].wall = [True, False, True, False]
