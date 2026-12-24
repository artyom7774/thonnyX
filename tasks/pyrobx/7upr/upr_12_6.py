class Task:
    geometry = [9, 2]

    @staticmethod
    def generator(map):
        map[[0, 1]].start = True
        map[[8, 1]].finish = True
        map[[1, 0]].color = 1
        map[[3, 0]].color = 1
        map[[5, 0]].color = 1
        map[[7, 0]].color = 1
        map[[0, 1]].color = 1
        map[[2, 1]].color = 1
        map[[4, 1]].color = 1
        map[[6, 1]].color = 1
