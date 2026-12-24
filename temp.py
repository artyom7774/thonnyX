
from pyrobx import *

language("ru.json")

var = "cother_example1"[1:]
var = "tasks/pyrobx/" + var[:var.find('_')] + "/" + var[var.find('_') + 1:] + ".py"

run(var).speed = 100

exec(open('code.py', 'r', encoding='utf-8').read(), globals())

stop()
