#!/usr/bin/python3

import sys
import uuid
import strict_winbcd
import shutil

# obj = strict_winbcd.BCD("/usr/lib/python3.13/site-packages/strict_winbcd/BCD.minimal")

obj = strict_winbcd.BCD("/home/fpemud/test10/stage4-mswin_7/partition0.mntdir/Boot/BCD.bak")
a = sys.stdout

for path, keys, vals in obj._nav.walk():
    for k, v in strict_winbcd.objects.knownguids.items():
        path = path.replace(k, v[0])
    print(path, file=a)
    for k, v in vals.items():
        v = str(v)
        for k2, v2 in strict_winbcd.objects.knownguids.items():
            v = v.replace(k2, v2[0])
        print(" " * len(path), k, v)

print(obj.description, file=a)
print(obj.default, file=a)
print(obj.osloaders, file=a)
print(obj.objects, file=a)
print("")
print(obj.get_boot_manager_info())

