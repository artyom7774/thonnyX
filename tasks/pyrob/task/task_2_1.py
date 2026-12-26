class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[1, 1]].finish = True
        map[[2, 1]].color = 1
        map[[1, 2]].color = 1
        map[[2, 2]].color = 1
        map[[3, 2]].color = 1
        map[[2, 3]].color = 1
