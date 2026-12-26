class Task:
    geometry = [7, 4]

    @staticmethod
    def generator(map):
        map[[1, 1]].start = True
        map[[0, 0]].finish = True
        map[[2, 0]].color = 1
        map[[3, 0]].color = 1
        map[[2, 2]].color = 2
        map[[3, 2]].color = 2
        map[[1, 0]].wall = [True, False, True, False]
        map[[2, 0]].wall = [True, False, True, False]
        map[[3, 0]].wall = [True, False, True, False]
        map[[4, 0]].wall = [True, False, True, False]
