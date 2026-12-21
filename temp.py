
from pyrobv import *

import traceback

@task
def c7prim_prim_14_1():
	try:
		pass
		exec(open('code.py', 'r', encoding='utf-8').read(), globals())
	except Exception as e:
		traceback.print_exc()

run(1)
