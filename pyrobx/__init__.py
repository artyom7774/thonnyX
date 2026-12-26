from pyrobx.window import Window, run, stop as finish
from pyrobx.translate import language

from pyrobx.control import process, player_can_move, player_move, player_fill, player_is_filled, player_get_radiation, player_get_temperature

left  = lt = move_left  = lambda x = 1: [process(lambda: player_move(1 if x >= 0 else -1, -1, 0), turn=False) for _ in range(abs(x))]
right = rt = move_right = lambda x = 1: [process(lambda: player_move(1 if x >= 0 else -1, 1, 0),  turn=False) for _ in range(abs(x))]
up    = mp = move_up    = lambda x = 1: [process(lambda: player_move(1 if x >= 0 else -1, 0, -1), turn=False) for _ in range(abs(x))]
down  = dn = move_down  = lambda x = 1: [process(lambda: player_move(1 if x >= 0 else -1, 0, 1),  turn=False) for _ in range(abs(x))]

wall_left  = w_left  = wlt = wall_is_on_the_left  = lambda: process(lambda: not player_can_move(-1, 0), turn=False)
wall_right = w_right = wrt = wall_is_on_the_right = lambda: process(lambda: not player_can_move(1, 0),  turn=False)
wall_up    = w_up    = wup = wall_is_above        = lambda: process(lambda: not player_can_move(0, -1), turn=False)
wall_down  = w_down  = wdn = wall_is_beneath      = lambda: process(lambda: not player_can_move(0, 1),  turn=False)

free_left  = f_left  = flt = free_is_on_the_left  = lambda: process(lambda: player_can_move(-1, 0), turn=False)
free_right = f_right = frt = free_is_on_the_right = lambda: process(lambda: player_can_move(1, 0),  turn=False)
free_up    = f_up    = fup = free_is_above        = lambda: process(lambda: player_can_move(0, -1), turn=False)
free_down  = f_down  = fdn = free_is_beneath      = lambda: process(lambda: player_can_move(0, 1),  turn=False)

radiation   = get_radiation   = lambda: process(lambda: player_get_radiation(),   turn=False)
temperature = get_temperature = lambda: process(lambda: player_get_temperature(), turn=False)

fill = fill_cell = lambda color = 2: process(lambda: player_fill(color))
filled = is_fill = cell_is_filled = lambda: process(player_is_filled)

stop = lambda: process(finish, turn=False)
