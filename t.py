#!/usr/bin/python3

import pybcd

#obj = pybcd.BCD("/usr/lib/python3.13/site-packages/pybcd/BCD.minimal")
obj = pybcd.BCD("td/BCD")

for k in obj:
    print(k)

print(obj.description)
print(obj.default)
print(obj.osloaders)
print(obj.objects)
