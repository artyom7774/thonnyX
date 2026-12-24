class Task:
    geometry = [12, 10]

    @staticmethod
    def generator(map):
        map[[1, 1]].start = True
        map[[6, 1]].finish = True

        map[[4, 4]].wall = [1, 1, 1, 1]
        map[[6, 1]].wall = [1, 0, 1, 0]

        map[[5, 1]].color = 1
