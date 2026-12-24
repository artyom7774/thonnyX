class Task:
    geometry = [11, 3]

    @staticmethod
    def generator(map):
        map[[10, 0]].start = True
        map[[10, 2]].finish = True
        map[[0, 0]].color = 1
        map[[2, 0]].color = 1
        map[[4, 0]].color = 1
        map[[6, 0]].color = 1
        map[[8, 0]].color = 1
        map[[10, 0]].color = 1
        map[[1, 2]].color = 1
        map[[3, 2]].color = 1
        map[[5, 2]].color = 1
        map[[7, 2]].color = 1
        map[[9, 2]].color = 1
        map[[2, 0]].wall = [True, True, False, False]
        map[[4, 0]].wall = [True, True, False, False]
        map[[6, 0]].wall = [True, True, False, False]
        map[[8, 0]].wall = [True, True, False, False]
        map[[10, 0]].wall = [True, True, False, True]
        map[[1, 2]].wall = [False, True, True, False]
        map[[3, 2]].wall = [False, True, True, False]
        map[[5, 2]].wall = [False, True, True, False]
        map[[7, 2]].wall = [False, True, True, False]
        map[[9, 2]].wall = [False, True, True, False]
