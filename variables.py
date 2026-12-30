# TODO ge

import collections
import traceback
import threading
import functools
import requests
import socket
import json
import time

TITLE = "Thonny X"


class cdict(collections.UserDict):
    def __init__(self, initial=None, function=None):
        self.function = function

        super().__init__(initial or {})

    def __setitem__(self, key, value):
        super().__setitem__(key, value)

        if self.function:
            self.function("set", key, value)

    def __delitem__(self, key):
        super().__delitem__(key)

        if self.function:
            self.function("delete", key, None)


class variables:
    VERSION_CAN_BE_UPDATED = False
    VERSION_EXISTS = False

    TASKS_VERSION_CAN_BE_UPDATED = False
    TASKS_VERSION_EXISTS = False

    TASKS_NEW_VERSION = None

    SOCKET_WAS_CREATED = False

    NEW_VERSION = "none"

    SPEED_CAPACITY = 5

    PYROBO_MODE = False
    TURTLE_MODE = False
    TASKS_MODE = False
    APPLIATION_MODE = False

    TURTLE_GRID_MODE = False

    TURTLE_MENU_INFORMATION_LINK = None
    ROROBO_MENU_INFORMATION_LINK = None
    TASKS_MENU_INFORMATION_LINK = None

    NOTEBOOK = None
    CONTENT_TEXT = ""

    TASKS_PATH_BY_NAME = {}

    SETTINGS = None

    TURTLE_TASK = ""
    PYROBO_TASK = ""
    TASK = ""

    RESULTS = {}

    @staticmethod
    def updateServerInformation(clazz, type, key, value):
        if not variables.SETTINGS["code"] or variables.SETTINGS["code"] == "----------------":
            return

        def process():
            try:
                response = requests.post(f"{variables.SETTINGS['server']}/post", json={
                    "code": variables.SETTINGS["code"],
                    "id": variables.SETTINGS["name"],

                    "task": f"{clazz}_{key}",
                    "status": value
                })

            except BaseException as e:
                print(e)

        thr = threading.Thread(target=lambda: process())
        thr.daemon = True
        thr.start()

    RUN_INFORMATION = {
        "turtle": cdict({}, functools.partial(updateServerInformation, "turtle")),

        "pyrob": cdict({}, functools.partial(updateServerInformation, "pyrob")),
        "tasks": cdict({}, functools.partial(updateServerInformation, "tasks")),
    }


def getStringVersion(version):
    version = version[1:]

    return "".join(version.split("."))


####################################################################################################

with open("version.json", "r", encoding="utf-8") as file:
    data = json.load(file)

VERSION = data["version"]

url = "https://raw.githubusercontent.com/Nrdnan/thonnyX-data/main/version.json"
response = requests.get(url)

new = json.loads(response.text) if response.status_code == 200 else None

print(new)

print(time.time(), data["time"], time.time() - data["time"], time.time() - data["time"] > eval(new["update"]))

if new is not None:
    if getStringVersion(VERSION) < getStringVersion(new["version"]):
        variables.VERSION_EXISTS = True

        if time.time() - data["time"] > eval(new["update"]):
            variables.VERSION_CAN_BE_UPDATED = True

variables.NEW_VERSION = new["version"]

####################################################################################################

with open("tasks/settings.json", "r", encoding="utf-8") as file:
    settings = json.load(file)

TASKS_VERSION = settings["version"]

url = "https://raw.githubusercontent.com/Nrdnan/thonnyX-data/main/tasks/settings.json"
response = requests.get(url)

ver = json.loads(response.text) if response.status_code == 200 else None

print(ver)

print(time.time(), data["time"], time.time() - data["time"], time.time() - data["time"] > eval(new["update"]))

if ver is not None:
    if getStringVersion(TASKS_VERSION) < getStringVersion(ver["version"]):
        variables.TASKS_VERSION_EXISTS = True

        if time.time() - data["time"] > eval(new["update"]):
            variables.TASKS_VERSION_CAN_BE_UPDATED = True

variables.TASKS_NEW_VERSION = ver["version"]

####################################################################################################

s1 = "\n"
s2 = "\t"

generatePyrobCode = lambda task, code: f"""
from pyrobx import *

import socket

language("ru.json")

window = run("tasks/pyrobx/{task.split('_')[0]}/{task}.py")
window.speed = {variables.SPEED_CAPACITY}

def function(succsesful):
    if succsesful:
        window.draw_player(color="#2bf033")

    else:
        window.draw_player(color="#cc3838") 
        
    with socket.create_connection(("127.0.0.1", 3521), timeout=5) as sock:
        sock.sendall(str(int(succsesful)).encode())

window.finish = function

{code}

stop()
"""

####################################################################################################

generateTurtleCode = lambda task, code, start: f"""
from turtle import *
import tkinter as tk

COLOR1 = "#EFEFEF"  # dark
COLOR2 = "#F3F3F3"  # light


def create_template():
    setup(660, 660)

    root = getscreen()._root
    root.resizable(False, False)
    root.attributes("-topmost", True)

    canvas = getcanvas()
    
    if {variables.TURTLE_GRID_MODE}:
        cell_size = 25
        half_width = 325
        half_height = 325
            
        for x in range(-half_width, half_width + 1, cell_size):
            canvas.create_line(x, -half_height, x, half_height, fill=COLOR2, width=1, tags="grid", capstyle=tk.BUTT, smooth=False)
    
        for y in range(-half_height, half_height + 1, cell_size):
            canvas.create_line(-half_width, y, half_width, y, fill=COLOR2, width=1, tags="grid", capstyle=tk.BUTT, smooth=False)
    
        canvas.create_line(-half_width, 0, half_width, 0, fill=COLOR1, width=2, tags="axes", capstyle=tk.BUTT, smooth=False)
        canvas.create_line(0, -half_height, 0, half_height, fill=COLOR1, width=2, tags="axes", capstyle=tk.BUTT, smooth=False)
    
        mark_size = 6
    
        for x in range(-half_width, half_width + 1, cell_size):
            if x != 0:
                canvas.create_line(x, -mark_size//2, x, mark_size//2, fill=COLOR1, width=1, tags="marks", capstyle=tk.BUTT, smooth=False)
    
        for y in range(-half_height, half_height + 1, cell_size):
            if y != 0:
                canvas.create_line(-mark_size//2, y, mark_size//2, y, fill=COLOR1, width=1, tags="marks", capstyle=tk.BUTT, smooth=False)

    update()

    return canvas


canvas = create_template()

{start}

pencolor((0, 0, 0))
pendown()

{code}

done()

"""

####################################################################################################

generateErrorTaskCode = lambda code, tasks: f"""
import sys

tasks = {tasks.split(s1)}

def input(prompt=""):
    if prompt:
        sys.stdout.write(prompt)

    if not tasks:
        print("Неверный формат данных")

        exit(0)

    return tasks.pop(0)

{code}
 
"""

####################################################################################################


def work():
    print("CREATE WORK")

    sock = socket.socket()
    sock.bind(("", 3521))
    sock.listen(1)

    while True:
        conn, addr = sock.accept()

        try:
            data = conn.recv(1024)

            if not data:
                continue

            status = int(data.decode())

            print(status)

            if variables.PYROBO_MODE:
                if variables.PYROBO_TASK not in variables.RUN_INFORMATION["pyrob"]:
                    variables.RUN_INFORMATION["pyrob"][variables.PYROBO_TASK] = 0

                variables.RUN_INFORMATION["pyrob"][variables.PYROBO_TASK] |= status

            print(variables.RUN_INFORMATION["pyrob"])

            import tkinter

            if variables.PYROBO_MODE:
                variables.ROROBO_MENU_INFORMATION_LINK.delete(0, tkinter.END)

            for name, complete in variables.RUN_INFORMATION["pyrob"].items():
                variables.ROROBO_MENU_INFORMATION_LINK.add_command(label=f"{name}: {('-', '+')[complete]}")

        except Exception as e:
            print(traceback.format_exc())

        finally:
            conn.close()

    sock.close()


def update():
    while True:
        time.sleep(1 / 60)

        if variables.NOTEBOOK is None:
            continue

        variables.CONTENT_TEXT = variables.NOTEBOOK.get_current_editor_content()


if not variables.SOCKET_WAS_CREATED:
    thr = threading.Thread(target=lambda: work())
    thr.daemon = True
    thr.start()

    thr = threading.Thread(target=lambda: update())
    thr.daemon = True
    thr.start()

    variables.SOCKET_WAS_CREATED = True

with open("settings.json", "r", encoding="utf-8") as file:
    variables.SETTINGS = json.load(file)


def update_results():
    while True:
        time.sleep(30)

        try:
            response = requests.get(f"{variables.SETTINGS['server']}/get", params={
                "code": variables.SETTINGS["code"]
            })

            if response.status_code == 200:
                variables.RESULTS = response.json()

                print(variables.RESULTS)

            else:
                print(response.status_code, response.text)

        except BaseException as e:
            print(e)


if variables.SETTINGS["code"] and variables.SETTINGS["code"] != "----------------" and variables.SETTINGS["teacher"]:
    thr = threading.Thread(target=lambda: update_results())
    thr.daemon = True
    thr.start()
