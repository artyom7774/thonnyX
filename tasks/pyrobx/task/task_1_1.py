class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[2, 1]].finish = True
