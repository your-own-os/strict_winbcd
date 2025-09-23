
import sys
from .common import *

if 'windows' in sys.platform:
    from .devicelocatewin import scan_devices as _scan
else:
    from .devicelocatelinux import scan_devices as _scan

_devices = {}

def scan_devices():
    global _devices
    _devices = _scan()

def entry_to_friendly(gpt, diskid, partid):
    return _devices.get((gpt, diskid, partid), ())
