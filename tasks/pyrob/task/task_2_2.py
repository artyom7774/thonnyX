class Task:
    geometry = [19, 9]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[16, 1]].finish = True
        map[[1, 1]].color = 1
        map[[5, 1]].color = 1
        map[[9, 1]].color = 1
        map[[13, 1]].color = 1
        map[[17, 1]].color = 1
        map[[0, 2]].color = 1
        map[[1, 2]].color = 1
        map[[2, 2]].color = 1
        map[[4, 2]].color = 1
        map[[5, 2]].color = 1
        map[[6, 2]].color = 1
        map[[8, 2]].color = 1
        map[[9, 2]].color = 1
        map[[10, 2]].color = 1
        map[[12, 2]].color = 1
        map[[13, 2]].color = 1
        map[[14, 2]].color = 1
        map[[16, 2]].color = 1
        map[[17, 2]].color = 1
        map[[18, 2]].color = 1
        map[[1, 3]].color = 1
        map[[5, 3]].color = 1
        map[[9, 3]].color = 1
        map[[13, 3]].color = 1
        map[[17, 3]].color = 1
