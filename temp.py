
from pyrobv import *

import traceback

@task
def ctask_task_4_11():
	try:
		pass
		exec(open('code.py', 'r', encoding='utf-8').read(), globals())
	except Exception as e:
		traceback.print_exc()

run(1)
