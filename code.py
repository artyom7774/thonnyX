visited = set()

def function(x, y):
    visited.add((x, y))
    fill()

    if not wlt() and (x - 1, y) not in visited:
        lt()
        function(x - 1, y)
        rt()

    if not wrt() and (x + 1, y) not in visited:
        rt()
        function(x + 1, y)
        lt()

    if not wup() and (x, y - 1) not in visited:
        up()
        function(x, y - 1)
        dn()

    if not wdn() and (x, y + 1) not in visited:
        dn()
        function(x, y + 1)
        up()
        
    clear()

function(1, 1)