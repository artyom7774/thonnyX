class Task:
    geometry = [5, 3]

    @staticmethod
    def generator(map):
        map[[2, 1]].start = True
        map[[2, 1]].finish = True
        map[[0, 0]].color = 1
        map[[4, 0]].color = 1
        map[[1, 1]].color = 1
        map[[3, 1]].color = 1
        map[[2, 2]].color = 1
