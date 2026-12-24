class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[4, 3]].finish = True
        map[[2, 2]].color = 1
