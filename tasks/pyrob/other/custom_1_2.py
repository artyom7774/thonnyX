import random

_rows = random.randint(5, 20)
_cols = random.randint(5, 20)


class Task:
    geometry = [_cols, _rows]

    @staticmethod
    def generator(map):
        start_r, start_c = 0, 0
        pr = random.randint(0, _rows - 1)
        pc = random.randint(0, _cols - 1)

        map[[pc, pr]].finish = True
        map[[pc, pr]].color = 1
        map[[start_c, start_r]].start = True

        edges = []
        for r in range(_rows):
            for c in range(_cols):
                if r + 1 < _rows:
                    edges.append(((r, c), (r + 1, c)))
                if c + 1 < _cols:
                    edges.append(((r, c), (r, c + 1)))

        random.shuffle(edges)

        parent = {}

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            parent[find(x)] = find(y)

        for r in range(_rows):
            for c in range(_cols):
                parent[(r, c)] = (r, c)

        mst = []
        for a, b in edges:
            if find(a) != find(b):
                union(a, b)
                mst.append((a, b))

        for a, b in edges:
            if (a, b) not in mst and (b, a) not in mst:
                (r1, c1), (r2, c2) = a, b
                if r1 == r2:
                    if c1 < c2:
                        map[[c1, r1]].wall[3] = True
                    else:
                        map[[c1, r1]].wall[1] = True
                else:
                    if r1 < r2:
                        map[[c1, r1]].wall[2] = True
                    else:
                        map[[c1, r1]].wall[0] = True
