import tkinter
import typing

if typing.TYPE_CHECKING:
    from pyrobx.window import Window


class Cell:
    def __init__(self) -> None:
        self.wall = [False, False, False, False]  # up, right, down, left

        self.start = False
        self.finish = False

        self.temperature = 0
        self.radiation = 0

        self.color = 0

    def draw(self, x: int, y: int, window: "Window", canvas: tkinter.Canvas) -> None:
        sx = x * window.size
        sy = y * window.size

        if self.finish:
            canvas.create_oval(window.padding + sx + 15, window.padding + sy + 15, window.padding + sx + 25, window.padding + sy + 25, fill="black")

        if self.wall[0]:
            canvas.create_line(window.padding + sx - 2, window.padding + sy, window.padding + sx + window.size + 2, window.padding + sy, fill="gray75", width=5)

        if self.wall[1]:
            canvas.create_line(window.padding + sx, window.padding + sy - 2, window.padding + sx, window.padding + sy + window.size + 2, fill="gray75", width=5)

        if self.wall[2]:
            canvas.create_line(window.padding + sx - 2, window.padding + sy + window.size, window.padding + sx + window.size + 2, window.padding + sy + window.size, fill="gray75", width=5)

        if self.wall[3]:
            canvas.create_line(window.padding + sx + window.size, window.padding + sy - 2, window.padding + sx + window.size, window.padding + sy + window.size + 2, fill="gray75", width=5)


class Map:
    def __init__(self, width: int, height: int, generator: typing.Callable) -> None:
        self.width = width
        self.height = height

        self.map = [[Cell() for i in range(self.width)] for _ in range(self.height)]

        self.generator = generator

        if self.generator is not None:
            self.generator(self)

        for x in range(self.width):
            self.map[self.height - 1][x].wall[2] = True
            self.map[0][x].wall[0] = True

        for y in range(self.height):
            self.map[y][self.width - 1].wall[3] = True
            self.map[y][0].wall[1] = True

    def __getitem__(self, pos: typing.List[int]) -> None:
        return self.map[pos[1]][pos[0]]

    def __setitem__(self, pos: typing.List[int]) -> None:
        return self.map[pos[1]][pos[0]]
