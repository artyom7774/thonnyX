class Task:
    geometry = [9, 9]

    @staticmethod
    def generator(map):
        map[[0, 4]].start = True
        map[[0, 4]].finish = True
        map[[4, 0]].color = 1
        map[[3, 1]].color = 1
        map[[5, 1]].color = 1
        map[[2, 2]].color = 1
        map[[6, 2]].color = 1
        map[[1, 3]].color = 1
        map[[7, 3]].color = 1
        map[[0, 4]].color = 1
        map[[8, 4]].color = 1
        map[[1, 5]].color = 1
        map[[7, 5]].color = 1
        map[[2, 6]].color = 1
        map[[6, 6]].color = 1
        map[[3, 7]].color = 1
        map[[5, 7]].color = 1
        map[[4, 8]].color = 1
