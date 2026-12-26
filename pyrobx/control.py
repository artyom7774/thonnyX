from pyrobx.translate import translate

from pyrobx import variables

import collections
import typing

directions = collections.defaultdict()

directions[(0  , -1)] = 0
directions[(-1 ,  0)] = 1
directions[(0  ,  1)] = 2
directions[(1  ,  0)] = 3

reverse = [2, 3, 0, 1]


def player_can_move(px: int, py: int) -> bool:
    window = variables.window

    if window.map[[window.player[0], window.player[1]]].wall[directions[(px, py)]]:
        return False

    if window.map[[window.player[0] + px, window.player[1] + py]].wall[reverse[directions[(px, py)]]]:
        return False

    return True


def player_move(count: int, px: int, py: int) -> None:
    if count < 0:
        player_move(-count, -px, -py)

        return

    for _ in range(count):
        window = variables.window

        window.wait_turn()

        assert player_can_move(px, py), translate("error.robot_can_not_move")

        window.player[0] += px
        window.player[1] += py

        window.draw()
        window.update()

        window.sleep(1 / window.speed)


def player_fill(color: int = 2) -> None:
    window = variables.window

    assert window.map[window.player].color != 0, translate("error.impossible_to_fill_this_cell")
    assert 1 < color < len(variables.colors), translate("error.invalid_color_number")

    if window.map[window.player].color == 1:
        window.map[window.player].color = color

        window.draw()

        window.update()


def player_is_filled() -> bool:
    window = variables.window

    return window.map[window.player].color >= 2


def player_get_radiation() -> int:
    window = variables.window

    return window.map[window.player].radiation


def player_get_temperature() -> int:
    window = variables.window

    return window.map[window.player].temperature


def process(command: typing.Callable, turn: bool = True):
    window = variables.window

    if turn:
        window.wait_turn()

    answer = command()

    if hasattr(window.task, "error"):
        verdict = window.task.error(window.map, window.player)

        if verdict[0]:
            window.finish(0)

        assert not verdict[0], verdict[1]

    return answer
