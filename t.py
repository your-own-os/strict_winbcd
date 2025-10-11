#!/usr/bin/python3

import pybcd

#obj = pybcd.BCD("/usr/lib/python3.13/site-packages/pybcd/BCD.minimal")
obj = pybcd.BCD("td/BCD")

for path, keys, vals in obj._nav.walk():
    print(path)
    for k, v in vals.items():
        print(" " * len(path), k, v)

print(obj.description)
print(obj.default)
print(obj.osloaders)
print(obj.objects)
