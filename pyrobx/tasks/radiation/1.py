import typing
import random


class Task:
    geometry = [20, 20]

    @staticmethod
    def generator(map):
        map[[0, 0]].start = True
        map[[19, 19]].finish = True

        for _ in range(25):
            x = random.randint(0, 19)
            y = random.randint(0, 19)

            map[[min(19, x + 1), y]].radiation = max(map[[min(19, x + 1), y]].radiation, 0.5)
            map[[max(0, x - 1), y]].radiation = max(map[[max(0, x - 1), y]].radiation, 0.5)
            map[[x, min(19, y + 1)]].radiation = max(map[[x, min(19, y + 1)]].radiation, 0.5)
            map[[x, max(0, y - 1)]].radiation = max(map[[x, max(0, y - 1)]].radiation, 0.5)

            map[[x, y]].radiation = 1

    @staticmethod
    def error(map, player: typing.List[int]) -> typing.Tuple[bool, str]:
        if map[player].radiation == 1:
            return True, "вы попали в очаг радиации"

        return False, ""

    @staticmethod
    def stop(map, player: typing.List[int]) -> bool:
        return map[player].finish
