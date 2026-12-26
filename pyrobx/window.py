from pyrobx.translate import translate

from pyrobx.map import Map

from pyrobx import variables

import importlib.resources
import importlib.util

import tkinter
import atexit
import typing
import json
import time
import os


class Window:
    padding = 5
    size = 40

    panel_gap = 10

    def __init__(self, task: str) -> None:
        variables.window = self

        self._speed = 1

        self.root = tkinter.Tk()
        self.root.title(translate("window.title"))

        self.root.attributes("-topmost", True)

        self.width = 0
        self.height = 0

        self.canvas = tkinter.Canvas(self.root, width=self.width, height=self.height, bg="white")

        self.name = task.split("/")[-1][:-3]
        self.task = None

        self.stopped = False
        self.running = False
        self.steps = 0

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        self.map = Map(0, 0, None)
        self.player = None

        self.title = ""
        self.description = ""

        self.panel = None
        self.panel_width = 0

        self.load(task)

        self.canvas.pack(expand=True, padx=(0, self.panel_width + self.panel_gap if self.panel_width else 0))

        self.resizing = False
        self.labels = []

        self.buttons = []
        self.icons = {}

        self.create()

        self.create_panel()

        self.update()

        self.gui()

        self.update()

        self.root.bind("<Configure>", self.configure)

    @property
    def speed(self) -> None:
        return self._speed

    @speed.setter
    def speed(self, val: int) -> None:
        self._speed = min(20, max(0.25, val))

    def create(self) -> None:
        configs = [("play", self._on_play), ("stop", self._on_stop), ("step", self._on_step)]

        self.icons["pause"] = self.icon("pause")

        for kind, callback in configs:
            self.icons[kind] = self.icon(kind)

            self.buttons.append(tkinter.Button(self.root, image=self.icons[kind], command=callback, borderwidth=2))

        self.refresh()

    def create_panel(self) -> None:
        if self.panel_width <= 0:
            return

        self.panel = tkinter.Frame(self.root, width=self.panel_width, bg="#f0f0f0")

        self.panel.place(in_=self.canvas, relx=1.0, x=self.panel_gap, rely=0.0, y=-self.size, anchor="nw", width=self.panel_width, height=self.height + self.padding + 2 + 2 * self.size)

        if self.title:
            tkinter.Label(self.panel, text=self.title, font=("Verdana", 14, "bold"), bg="#f0f0f0", wraplength=self.panel_width - 8, justify="left", anchor="w").pack(fill="x", padx=4, pady=(10, 4))

        if self.description:
            text = tkinter.Text(self.panel, wrap="word", font=("Verdana", 10), bg="#f0f0f0", borderwidth=0, highlightthickness=0, relief="flat")

            text.pack(fill="both", expand=True, padx=4, pady=(0, 10))

            text.insert("1.0", self.description)
            text.config(state="disabled")

    def refresh(self) -> None:
        self.buttons[0].config(image=self.icons["pause" if self.running else "play"])

    def icon(self, kind: str) -> tkinter.PhotoImage:
        fg = {"play": "#2bf033", "pause": "#e0a800", "stop": "#cc3838", "step": "#3a7bd5"}[kind]

        size = 32

        rows = []

        for y in range(size):
            row = []

            for x in range(size):
                row.append(fg if self.pixel(kind, x, y, size) else "#d9d9d9")

            rows.append(tuple(row))

        img = tkinter.PhotoImage(width=size, height=size)
        img.put(tuple(rows))

        return img

    def pixel(self, kind: str, x: int, y: int, size: int) -> bool:
        if kind == "play":
            ax, ay = size * 0.28, size * 0.15
            bx, by = size * 0.28, size * 0.85
            cx, cy = size * 0.85, size * 0.5

            return self.triangle(x, y, ax, ay, bx, by, cx, cy)

        if kind == "pause":
            return (size * 0.2 <= x <= size * 0.4 or size * 0.6 <= x <= size * 0.8) and size * 0.18 <= y <= size * 0.82

        if kind == "stop":
            return size * 0.22 <= x <= size * 0.78 and size * 0.22 <= y <= size * 0.78

        if kind == "step":
            ax, ay = size * 0.12, size * 0.2
            bx, by = size * 0.12, size * 0.8
            cx, cy = size * 0.5, size * 0.5

            return self.triangle(x, y, ax, ay, bx, by, cx, cy) or (size * 0.62 <= x <= size * 0.76 and size * 0.2 <= y <= size * 0.8)

        return False

    @staticmethod
    def triangle(px, py, ax, ay, bx, by, cx, cy) -> bool:
        def sign(x1, y1, x2, y2, x3, y3):
            return (x1 - x3) * (y2 - y3) - (x2 - x3) * (y1 - y3)

        d1 = sign(px, py, ax, ay, bx, by)
        d2 = sign(px, py, bx, by, cx, cy)
        d3 = sign(px, py, cx, cy, ax, ay)

        return not (((d1 < 0) or (d2 < 0) or (d3 < 0)) and ((d1 > 0) or (d2 > 0) or (d3 > 0)))

    def _on_play(self) -> None:
        self.running = not self.running

        self.refresh()

    def _on_stop(self) -> None:
        self.running = False

        self.refresh()

    def _on_step(self) -> None:
        self.running = False
        self.steps += 1

        self.refresh()

    def _on_close(self) -> None:
        self.stopped = True

        self.root.destroy()

    def wait_turn(self) -> None:
        while True:
            self.update()

            if self.stopped:
                raise SystemExit

            if self.running:
                return

            if self.steps > 0:
                self.steps -= 1

                return

            time.sleep(1 / 60)

    def configure(self, event) -> None:
        if event.widget is not self.root:
            return

        if self.resizing:
            return

        self.resizing = True

        self.root.after_idle(self.gui)

    def gui(self) -> None:
        self.resizing = False

        px = self.canvas.winfo_x()
        py = self.canvas.winfo_y()

        for label in self.labels:
            label.destroy()

        self.labels = []

        for x in range(self.map.width):
            self.labels.append(tkinter.Label(anchor="center", text=f"{x + 1}", font=("Verdana", 14)))
            self.labels[-1].place(x=self.padding + px + x * self.size, y=py - self.size, width=self.size, height=self.size)

        for y in range(self.map.height):
            self.labels.append(tkinter.Label(anchor="center", text=f"{y + 1}", font=("Verdana", 14)))
            self.labels[-1].place(x=px - self.size, y=self.padding + py + y * self.size, width=self.size, height=self.size)

        for i, btn in enumerate(self.buttons):
            x = self.padding + px + i * self.size
            y = py + self.padding + self.height + 4

            btn.place(x=int(x) + 4, y=int(y) + 4, width=self.size - 8, height=self.size - 8)

    def update(self) -> None:
        try:
            self.root.update_idletasks()

            self.root.update()

        except tkinter.TclError:
            self.stopped = True

            raise SystemExit

    def sleep(self, seconds: float) -> None:
        end = time.perf_counter() + seconds

        while time.perf_counter() < end:
            if self.stopped:
                raise SystemExit

            self.update()

            time.sleep(1 / 60)

    def load(self, task: str) -> None:
        if task is None:
            self.init(10, 10, None)

            return

        if os.path.exists(task):
            spec = importlib.util.spec_from_file_location("task", task)

        elif os.path.exists(importlib.resources.files("pyrobx.tasks").joinpath(task)):
            spec = importlib.util.spec_from_file_location("task", importlib.resources.files("pyrobx.tasks").joinpath(task))

        else:
            raise FileNotFoundError(translate("error.not_found_task"))

        self.root.title(f"{translate('window.title')}: {task}")

        self.task = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.task)

        self.task = self.task.Task

        with open(importlib.resources.files("pyrobx.config").joinpath("description.json"), "r", encoding="utf-8") as file:
            var = json.load(file).get(self.name, {"title": "", "description": ""})

        self.title = var["title"]
        self.description = var["description"]

        self.init(*self.task.geometry, self.task.generator)

    def init(self, width: int, height: int, generator: typing.Callable) -> None:
        self.panel_width = 300 if (self.title or self.description) else 0

        self.width = self.size * width
        self.height = self.size * height

        scw = self.size * (width + 2) + 20 + self.panel_width + (self.panel_gap if self.panel_width else 0)
        sch = self.size * (height + 2) + 20

        self.root.geometry(f"{scw}x{sch}+{(self.root.winfo_screenwidth() // 2) - (scw // 2)}+{(self.root.winfo_screenheight() // 2) - (sch // 2)}")

        self.canvas.config(width=self.width + 1 * self.padding + 2, height=self.height + 1 * self.padding + 2)

        self.map = Map(width, height, generator)

        for x in range(self.map.width):
            for y in range(self.map.height):
                if self.map[[x, y]].start:
                    self.player = [x, y]

        assert self.player, translate("error.not_found_start_position")

        self.draw()

    def draw(self) -> None:
        self.canvas.delete("all")

        self.canvas.create_rectangle(0, 0, self.width + 2 * self.padding + 2, self.height + 2 * self.padding + 2, fill="lightgray")

        for x in range(self.map.width):
            for y in range(self.map.height):
                base = variables.rgb(variables.colors[self.map[[x, y]].color])
                radiation = (129, 253, 73)

                color = tuple([int((base[i] + radiation[i] * self.map[[x, y]].radiation ** 2) / (1 + self.map[[x, y]].radiation ** 2)) for i in range(3)])

                color = variables.hex(color)

                self.canvas.create_rectangle(self.padding + x * self.size, self.padding + y * self.size, self.padding + (x + 1) * self.size, self.padding + (y + 1) * self.size, fill=color, outline="lightgray", width=2)


        for x in range(self.map.width):
            for y in range(self.map.height):
                self.map[[x, y]].draw(x, y, self, self.canvas)

        self.draw_player()

    def draw_player(self, color: str = "lightgray") -> None:
        cx = self.padding + self.player[0] * self.size + self.size // 2
        cy = self.padding + self.player[1] * self.size + self.size // 2

        r = self.size // 2 - 6

        self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r, fill="", outline=color, width=5)

    def finish(self, succsesful: bool) -> None:
        window = variables.window

        if succsesful:
            window.draw_player(color="#2bf033")

        else:
            window.draw_player(color="#cc3838")


def mainloop(window: Window) -> None:
    try:
        if window.root.winfo_exists():
            window.root.mainloop()

    except tkinter.TclError:
        pass


def run(task: str = None) -> Window:
    window = Window(task)
    window.update()

    atexit.register(mainloop, window)

    return window


def stop() -> None:
    window = variables.window

    succsesful = True

    if not hasattr(window.task, "stop"):
        if not window.map[window.player].finish:
            succsesful = False

        for x in range(window.map.width):
            for y in range(window.map.height):
                if window.map[[x, y]].color == 1:
                    succsesful = False

    else:
        succsesful = window.task.stop(window.map, window.player)

    window.finish(succsesful)
