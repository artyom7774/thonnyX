class Task:
    geometry = [5, 5]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[0, 4]].finish = True
        map[[1, 0]].color = 1
        map[[2, 0]].color = 1
        map[[3, 0]].color = 1
        map[[0, 1]].color = 1
        map[[2, 1]].color = 1
        map[[4, 1]].color = 1
        map[[0, 2]].color = 1
        map[[1, 2]].color = 1
        map[[3, 2]].color = 1
        map[[4, 2]].color = 1
        map[[0, 3]].color = 1
        map[[2, 3]].color = 1
        map[[4, 3]].color = 1
        map[[1, 4]].color = 1
        map[[2, 4]].color = 1
        map[[3, 4]].color = 1
