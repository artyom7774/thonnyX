class Task:
    geometry = [11, 2]

    @staticmethod
    def generator(map):
        map[[10, 0]].start = True
        map[[0, 0]].finish = True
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
        map[[1, 1]].color = 1
        map[[2, 1]].color = 1
        map[[3, 1]].color = 1
        map[[4, 1]].color = 1
        map[[5, 1]].color = 1
        map[[6, 1]].color = 1
        map[[7, 1]].color = 1
        map[[8, 1]].color = 1
        map[[9, 1]].color = 1
        map[[10, 1]].color = 1
        map[[1, 0]].wall = [True, False, False, True]
        map[[3, 0]].wall = [True, False, False, True]
        map[[5, 0]].wall = [True, False, False, True]
        map[[7, 0]].wall = [True, False, False, True]
        map[[9, 0]].wall = [True, False, False, True]
        map[[0, 1]].wall = [False, True, True, True]
        map[[2, 1]].wall = [False, False, True, True]
        map[[4, 1]].wall = [False, False, True, True]
        map[[6, 1]].wall = [False, False, True, True]
        map[[8, 1]].wall = [False, False, True, True]
        map[[10, 1]].wall = [False, False, True, True]
