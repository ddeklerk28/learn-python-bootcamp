# https://docs.python.org/3/py-modindex.html
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import math
import requests
import my_modules.my_module

print(math.sqrt(16))

my_modules.my_module.hello()
r = requests.get('https://www.google.com')
print(r.text)