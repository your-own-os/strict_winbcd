#!/usr/bin/python3

import uuid
import strict_winbcd
import strict_winbcd.objects
import shutil

# obj = strict_winbcd.BCD("/usr/lib/python3.13/site-packages/strict_winbcd/BCD.minimal")

shutil.copy("/usr/lib/python3.13/site-packages/strict_winbcd/BCD.minimal", "BCD2")
obj = strict_winbcd.BCD("BCD2", readonly=False)
obj.create("desc", uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), uuid.uuid4(), uuid.uuid4())


obj = strict_winbcd.BCD("BCD2")
a = open("a.txt", "w")

for path, keys, vals in obj._nav.walk():
    for k, v in strict_winbcd.objects.knownguids.items():
        path = path.replace(k, v[0])
    print(path, file=a)
    for k, v in vals.items():
        print(" " * len(path), k, v, file=a)

print(obj.description, file=a)
print(obj.default, file=a)
print(obj.osloaders, file=a)
print(obj.objects, file=a)
a.close()


obj = strict_winbcd.BCD("td/BCD")
a = open("b.txt", "w")

for path, keys, vals in obj._nav.walk():
    for k, v in strict_winbcd.objects.knownguids.items():
        path = path.replace(k, v[0])
    print(path, file=a)
    for k, v in vals.items():
        print(" " * len(path), k, v, file=a)

print(obj.description, file=a)
print(obj.default, file=a)
print(obj.osloaders, file=a)
print(obj.objects, file=a)
a.close()
