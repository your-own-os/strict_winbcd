#!/usr/bin/python3

import sys
import uuid
import pybcd
import shutil

# obj = pybcd.BCD("/usr/lib/python3.13/site-packages/pybcd/BCD.minimal")

obj = pybcd.BCD("td/BCD")
a = sys.stdout

for path, keys, vals in obj._nav.walk():
    print(path, file=a)
    for k, v in vals.items():
        print(" " * len(path), k, v)

print(obj.description, file=a)
print(obj.default, file=a)
print(obj.osloaders, file=a)
print(obj.objects, file=a)
