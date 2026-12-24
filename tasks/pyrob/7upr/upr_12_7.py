class Task:
    geometry = [5, 9]

    @staticmethod
    def generator(map):
        map[[1, 1]].start = True
        map[[1, 1]].finish = True
        map[[1, 1]].color = 1
        map[[2, 1]].color = 1
        map[[3, 1]].color = 1
        map[[1, 2]].color = 1
        map[[3, 2]].color = 1
        map[[1, 3]].color = 1
        map[[3, 3]].color = 1
        map[[2, 4]].color = 1
        map[[1, 5]].color = 1
        map[[3, 5]].color = 1
        map[[1, 6]].color = 1
        map[[3, 6]].color = 1
        map[[1, 7]].color = 1
        map[[2, 7]].color = 1
        map[[3, 7]].color = 1
