class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[3, 3]].finish = True
        map[[9, 9]].finish = True
        map[[0, 0]].color = 1
        map[[1, 1]].color = 1
        map[[2, 2]].color = 1
        map[[3, 3]].color = 1
        map[[4, 4]].color = 1
        map[[5, 5]].color = 1
        map[[6, 6]].color = 1
        map[[7, 7]].color = 1
        map[[8, 8]].color = 1
        map[[9, 9]].color = 1
        map[[4, 2]].wall = [True, False, True, False]
        map[[5, 2]].wall = [True, False, True, False]
        map[[6, 2]].wall = [True, False, True, False]
        map[[7, 2]].wall = [True, False, True, False]
