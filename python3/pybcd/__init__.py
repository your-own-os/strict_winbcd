"""PyBCD - A Python library for reading and writing Windows BCD (Boot Configuration Data) files."""

__version__ = '0.1.0'

from .util import BootMode

from .util import REG_NONE
from .util import REG_SZ
from .util import REG_EXPAND_SZ
from .util import REG_BINARY
from .util import REG_DWORD
from .util import REG_DWORD_BIG_ENDIAN
from .util import REG_LINK
from .util import REG_MULTI_SZ
from .util import REG_RESOURCE_LIST
from .util import REG_FULL_RESOURCE_DESCRIPTIOR
from .util import REG_RESOURCE_REQUIREMENTS_LISTS
from .util import REG_QWORD

from .bcd import BCD
from .bcdobject import BCDObject
from .bcdelement import BCDElement

from .bcd import new_bcd

__all__ = [
    "BootMode",
    'REG_NONE',
    'REG_SZ',
    'REG_EXPAND_SZ',
    'REG_BINARY',
    'REG_DWORD',
    'REG_DWORD_BIG_ENDIAN',
    'REG_LINK',
    'REG_MULTI_SZ',
    'REG_RESOURCE_LIST',
    'REG_FULL_RESOURCE_DESCRIPTIOR',
    'REG_RESOURCE_REQUIREMENTS_LISTS',
    'REG_QWORD',
    'BCD',
    'BCDObject',
    'BCDElement',
    'new_bcd',
]
