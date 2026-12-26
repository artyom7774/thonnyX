import random

_rows = random.randint(5, 10)
_cols = random.randint(5, 10)


class Task:
    geometry = [_cols, _rows]

    @staticmethod
    def generator(map):
        start_r, start_c = 0, 0
        pr = random.randint(0, _rows - 1)
        pc = random.randint(0, _cols - 1)

        map[[pc, pr]].finish = True
        map[[pc, pr]].color = 2
        map[[start_c, start_r]].start = True

        path = []
        r, c = start_r, start_c
        while r != pr or c != pc:
            path.append((r, c))
            if r < pr:
                r += 1
            elif r > pr:
                r -= 1
            elif c < pc:
                c += 1
            elif c > pc:
                c -= 1
        path.append((pr, pc))
        path = set(path)

        for r in range(_rows):
            for c in range(_cols):
                if (r, c) not in path:
                    if random.random() < 0.4:
                        wall_dir = random.choice(["top", "bottom", "left", "right"])
                        if wall_dir == "top":
                            map[[c, r]].wall[0] = True
                        elif wall_dir == "bottom":
                            map[[c, r]].wall[2] = True
                        elif wall_dir == "left":
                            map[[c, r]].wall[1] = True
                        elif wall_dir == "right":
                            map[[c, r]].wall[3] = True
