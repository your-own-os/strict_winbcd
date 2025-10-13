################################################################################
# The MIT License (MIT)
#
# Copyright (c) 2014 Kevin Haroldsen
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
################################################################################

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
