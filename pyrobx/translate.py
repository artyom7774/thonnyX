import importlib.resources

import json

bundle = {}


def translate(text: str) -> str:
    return bundle.get(text, text)


def language(path: str) -> None:
    global bundle

    with open(path, "r", encoding="utf-8") as file:
        bundle = json.load(file)


language(importlib.resources.files("pyrobx.config").joinpath("bundle.json"))
