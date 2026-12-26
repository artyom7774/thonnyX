class Task:
    geometry = [3, 3]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[0, 0]].finish = True
        map[[0, 0]].color = 1
        map[[1, 0]].color = 1
        map[[2, 0]].color = 1
        map[[0, 1]].color = 1
        map[[2, 1]].color = 1
        map[[0, 2]].color = 1
        map[[1, 2]].color = 1
        map[[2, 2]].color = 1
