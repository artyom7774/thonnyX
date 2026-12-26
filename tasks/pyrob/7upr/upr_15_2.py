class Task:
    geometry = [5, 5]

    @staticmethod
    def generator(map):
        map[[2, 2]].start = True
        map[[0, 0]].finish = True
        map[[3, 2]].color = 2
        map[[2, 0]].wall = [True, False, True, False]
        map[[2, 2]].wall = [False, True, True, False]
        map[[3, 2]].wall = [False, False, False, True]
