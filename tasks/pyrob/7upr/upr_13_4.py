class Task:
    geometry = [11, 1]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[10, 0]].finish = True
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
