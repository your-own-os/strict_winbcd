#!/usr/bin/python3

import os
import shutil

dn = "../python3/pybcd"
for fn in os.listdir(dn):
    fullfn = os.path.join(dn, fn)
    if os.path.isdir(fullfn):
        continue
    dstfullfn = os.path.join("/usr/lib/python3.13/site-packages/pybcd", fn)
    shutil.copy(fullfn, dstfullfn)
    print(dstfullfn)
