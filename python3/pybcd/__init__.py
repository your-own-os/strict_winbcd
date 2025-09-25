"""PyBCD - A Python library for reading and writing Windows BCD (Boot Configuration Data) files."""

__version__ = '0.1.0'

from .bcd import BCD
from .bcdobject import BCDObject
from .bcdelement import BCDElement

from .hivenavigator import REG_NONE
from .hivenavigator import REG_SZ
from .hivenavigator import REG_EXPAND_SZ
from .hivenavigator import REG_BINARY
from .hivenavigator import REG_DWORD
from .hivenavigator import REG_DWORD_BIG_ENDIAN
from .hivenavigator import REG_LINK
from .hivenavigator import REG_MULTI_SZ
from .hivenavigator import REG_RESOURCE_LIST
from .hivenavigator import REG_FULL_RESOURCE_DESCRIPTIOR
from .hivenavigator import REG_RESOURCE_REQUIREMENTS_LISTS
from .hivenavigator import REG_QWORD

__all__ = [
    'BCD',
    'BCDObject',
    'BCDElement',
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
    'REG_QWORD'
]
