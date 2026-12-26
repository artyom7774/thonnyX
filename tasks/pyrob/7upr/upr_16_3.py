import random

_dl = random.randint(9, 20)


class Task:
    geometry = [_dl, 9]

    @staticmethod
    def generator(map):
        def wall_right(row, col):
            if col == _dl - 1:
                return True
            if map[[col, row]].wall[3]:
                return True
            if col + 1 < _dl and map[[col + 1, row]].wall[1]:
                return True
            return False

        row = 0
        col = 0
        l = _dl - 1

        for i in range(1, 5):
            for j in range(l):
                map[[col, row]].wall[2] = True
                map[[col, row]].color = 1
                col += 1

            if not wall_right(row, col):
                map[[col, row]].wall[3] = True
            map[[col, row]].color = 1
            row += 1

            if not wall_right(row, col):
                map[[col, row]].wall[3] = True

            for j in range(l - 1):
                map[[col, row]].wall[2] = True
                map[[col, row]].color = 1
                col -= 1

            map[[col, row]].wall[1] = True
            map[[col, row]].color = 1
            row += 1
            map[[col, row]].wall[1] = True
            l -= 2

        for i in range(l + 1):
            map[[col, row]].color = 1
            col += 1

        map[[_dl - 4, 8]].wall[1] = True
        map[[_dl - 5, 8]].finish = True
        map[[0, 0]].start = True
