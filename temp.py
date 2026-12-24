
from pyrobx import *

language("ru.json")

var = "c7upr_upr_12_6"[1:]
var = "tasks/pyrobx/" + var[:var.find('_')] + "/" + var[var.find('_') + 1:] + ".py"

run(var).speed = 1

exec(open('code.py', 'r', encoding='utf-8').read(), globals())

stop()
