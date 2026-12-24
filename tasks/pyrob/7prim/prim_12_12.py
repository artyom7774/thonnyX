class Task:
    geometry = [7, 3]

    @staticmethod
    def generator(map):
        map[[3, 1]].start = True
        map[[3, 1]].finish = True
        map[[1, 0]].color = 1
        map[[4, 0]].color = 1
        map[[5, 0]].color = 1
        map[[6, 0]].color = 1
        map[[0, 1]].color = 1
        map[[1, 1]].color = 1
        map[[2, 1]].color = 1
        map[[4, 1]].color = 1
        map[[6, 1]].color = 1
        map[[1, 2]].color = 1
        map[[4, 2]].color = 1
        map[[5, 2]].color = 1
        map[[6, 2]].color = 1
