
from pyrobv import *

import traceback

@task
def cother_custom_1_2():
	try:
		pass
		exec(open('code.py', 'r', encoding='utf-8').read(), globals())
	except Exception as e:
		traceback.print_exc()

run(1)
