"""PyBCD - A Python library for reading and writing Windows BCD (Boot Configuration Data) files."""

__version__ = '0.1.0'

# Import main classes for easier access
from .bcd import BCD
from .bcdobject import BCDObject
from .bcdelement import BCDElement
from .hivenavigator import HiveNavigator

# Import constants
from .hivenavigator import REG_NONE, REG_SZ, REG_EXPAND_SZ, REG_BINARY, REG_DWORD, \
                          REG_DWORD_BIG_ENDIAN, REG_LINK, REG_MULTI_SZ, \
                          REG_RESOURCE_LIST, REG_FULL_RESOURCE_DESCRIPTIOR, \
                          REG_RESOURCE_REQUIREMENTS_LISTS, REG_QWORD

__all__ = [
    'BCD',
    'BCDObject',
    'BCDElement',
    'HiveNavigator',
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