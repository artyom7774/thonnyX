class Task:
    geometry = [11, 2]

    @staticmethod
    def generator(map):
        map[[10, 0]].start = True
        map[[0, 0]].finish = True
        map[[0, 0]].color = 1
        map[[1, 0]].color = 1
        map[[2, 0]].color = 1
        map[[3, 0]].color = 1
        map[[4, 0]].color = 1
        map[[5, 0]].color = 1
        map[[6, 0]].color = 1
        map[[7, 0]].color = 1
        map[[8, 0]].color = 1
        map[[9, 0]].color = 1
        map[[10, 0]].color = 1
        map[[1, 0]].wall = [True, True, False, False]
        map[[2, 0]].wall = [True, True, False, False]
        map[[3, 0]].wall = [True, True, False, False]
        map[[4, 0]].wall = [True, True, False, False]
        map[[5, 0]].wall = [True, True, False, False]
        map[[6, 0]].wall = [True, True, False, False]
        map[[7, 0]].wall = [True, True, False, False]
        map[[8, 0]].wall = [True, True, False, False]
        map[[9, 0]].wall = [True, True, False, False]
        map[[10, 0]].wall = [True, True, False, True]
