import tkinter
import typing

colors = [
    "white",
    "lightyellow",
    "lightblue"
]

window = None


def rgb(color: str) -> typing.Tuple[int, int, int]:
    r16, g16, b16 = (tkinter._default_root).winfo_rgb(color)

    return r16 >> 8, g16 >> 8, b16 >> 8


def hex(rgb: typing.Tuple[int, int, int]) -> str:
    r, g, b = rgb

    return f"#{r:02x}{g:02x}{b:02x}"
