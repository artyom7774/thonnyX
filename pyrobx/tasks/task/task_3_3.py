class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        map[[2, 2]].start = True
        map[[2, 3]].finish = True
        map[[2, 2]].wall = [True, True, False, True]
