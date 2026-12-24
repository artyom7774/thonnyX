class Task:
    geometry = [10, 10]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[9, 9]].finish = True
