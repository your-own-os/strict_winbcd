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

import os
import uuid
import shutil
import struct
import functools
from .util import REG_SZ, REG_MULTI_SZ, REG_BINARY, REG_DWORD, HiveNavigator, guid_bracket, load_hive
from .objects import ObjectType, ObjectAppType, ObjectInheritClass, alias2guid, create_object_type
from .elements import ElementClass, ElementFormat, create_element_type
from .bcdobject import BCDObject, knownguids


class BCD:

    def __init__(self, src, readonly=True):
        self._src = src
        self._hive = load_hive(src, readonly)
        self._nav = HiveNavigator(self._hive, self._hive.root())
        self._objects = None

    @property
    @functools.lru_cache(maxsize=None)
    def description(self):
        return self._nav.value('KeyName', path='/Description')

    @property
    def objects(self):
        if self._objects is None:
            self._generate_objects()
        return self._objects

    @property
    def osloaders(self):
        return [i for i in self.objects if i._type_info == (1, 2, 3) or i._type_info == (1, 3, 3)]

    @property
    def default(self):
        try:
            return self[self.bootmgr.default]
        except AttributeError:
            return None

    def guid_to_known(self, guid):
        guid = guid_bracket(guid)

        v = knownguids.get(guid)

        if v:
            return v[0]

        default = self.default

        if default and guid == default.guid:
            return '{default}'
        else:
            return guid

    # FIXME: this is not flexible at all
    def create(self, description, disk_uuid, efi_part_uuid, win_part_uuid, loader_uuid, resume_uuid):
        assert self._nav.tell() == '/'

        assert isinstance(disk_uuid, uuid.UUID)
        assert isinstance(efi_part_uuid, uuid.UUID)
        assert isinstance(win_part_uuid, uuid.UUID)
        assert isinstance(loader_uuid, uuid.UUID)
        assert isinstance(resume_uuid, uuid.UUID)

        def _uuid_to_device_id(uuid_val):
            # uuids are encoded with little endian for some parts
            return bytearray(uuid_val.bytes_le)

        def _create_device_value(disk_uuid, part_uuid):
            result = bytearray(0x58)
            # type is qualified partition
            result[0x10] = 0x06
            # unknown
            result[0x18] = 0x48
            # partition id
            result[0x20:0x20 + 16] = _uuid_to_device_id(part_uuid)
            result[0x38:0x38 + 16] = _uuid_to_device_id(disk_uuid)
            return bytes(result)

        # create "Description"
        nav = self._nav.create_subkey('Description')
        if True:
            nav.set_value('KeyName', REG_SZ, 'BCD00000000')
            nav.set_value('System', REG_DWORD, 0x1)
            nav.set_value('TreatAsSystem', REG_DWORD, 0x1)

        # create "Objects"
        nav = self._nav.create_subkey('Objects')
        if True:
            nav2 = nav.create_subkey(alias2guid('emssettings'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    # EMS enabled
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0x20, '16000020'))
                    if True:
                        nav4.set_value('Element', REG_BINARY, b'\x00')

            nav2 = nav.create_subkey(alias2guid('dbgsettings'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Integer, 0x11, '15000011'))
                    if True:
                        # Debugger type
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x4))

            nav2 = nav.create_subkey(alias2guid('badmemory'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
                nav3 = nav2.create_subkey('Elements')

            nav2 = nav.create_subkey(alias2guid('globalsettings'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                    if True:
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("dbgsettings"), alias2guid("emssettings"), alias2guid("badmemory")])

            nav2 = nav.create_subkey(alias2guid('hypervisorsettings'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Application, 0x3, 0x20200003))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xf3, '250000f3'))
                    if True:
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x0))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xf4, '250000f4'))
                    if True:
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x1))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xf5, '250000f5'))
                    if True:
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 115200))

            nav2 = nav.create_subkey(alias2guid('bootloadersettings'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Application, 0x3, 0x20200003))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                    if True:
                        # Inherit
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings"), alias2guid("hypervisorsettings")])

            nav2 = nav.create_subkey(guid_bracket(str(loader_uuid)))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.WinBootMgr, 0x4, 0x10200004))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                    if True:
                        # Application device
                        nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, win_part_uuid))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                    if True:
                        # Application path
                        nav4.set_value('Element', REG_SZ, r'\windows\system32\winload.efi')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                    if True:
                        # Description
                        nav4.set_value('Element', REG_SZ, description)
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                    if True:
                        # Preferred locale
                        nav4.set_value('Element', REG_SZ, r'en-US')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                    if True:
                        # Inherit
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("bootloadersettings")])
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0x60, '16000060'))
                    if True:
                        # Isolated execution context
                        nav4.set_value('Element', REG_BINARY, b'\x01')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.IntegerList, 0x77, '17000077'))
                    if True:
                        # Allowed in memory settings, but 0x15000075 is ???
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x15000075))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Device, 0x1, '21000001'))
                    if True:
                        # OS device
                        nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, win_part_uuid))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.String, 0x2, '22000002'))
                    if True:
                        # System root
                        nav4.set_value('Element', REG_SZ, r'\windows')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Object, 0x3, '23000003'))
                    if True:
                        # Associated resume object
                        nav4.set_value('Element', REG_SZ, guid_bracket(str(resume_uuid)))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x20, '25000020'))
                    if True:
                        # Nx policy, 0 is opt in
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xc2, '250000c2'))
                    if True:
                        # Boot menu policy, 1 is standard
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x1))

            nav2 = nav.create_subkey(alias2guid('bootmgr'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.FirmwareMgr, 0x2, 0x10100002))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                    if True:
                        # Application device
                        nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, efi_part_uuid))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                    if True:
                        # Application path
                        nav4.set_value('Element', REG_SZ, r'\EFI\Microsoft\Boot\bootmgfw.efi')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                    if True:
                        # Description
                        nav4.set_value('Element', REG_SZ, r'Windows Boot Manager')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                    if True:
                        # Preferred locale
                        nav4.set_value('Element', REG_SZ, r'en-US')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                    if True:
                        # Inherit
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings")])
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Object, 0x3, '23000003'))
                    if True:
                        # Default object
                        nav4.set_value('Element', REG_SZ, guid_bracket(str(loader_uuid)))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Object, 0x6, '23000006'))
                    if True:
                        # Resume object
                        nav4.set_value('Element', REG_SZ, guid_bracket(str(resume_uuid)))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.ObjectList, 0x1, '24000001'))
                    if True:
                        # Display order
                        nav4.set_value('Element', REG_MULTI_SZ, [guid_bracket(str(loader_uuid))])
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.ObjectList, 0x10, '24000010'))
                    if True:
                        # Tools display order
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("memdiag")])
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x4, '25000004'))
                    if True:
                        # Timeout, 30 seconds
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 30))

            nav2 = nav.create_subkey(alias2guid('fwbootmgr'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.FirmwareMgr, 0x1, 0x10100001))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.ObjectList, 0x1, '24000001'))
                    if True:
                        # Display order
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("bootmgr")])
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x4, '25000004'))
                    if True:
                        # Timeout
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0))

            nav2 = nav.create_subkey(alias2guid('memdiag'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.WinBootMgr, 0x5, 0x10200005))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                    if True:
                        # Application device
                        nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, efi_part_uuid))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                    if True:
                        # Application path
                        nav4.set_value('Element', REG_SZ, r'\EFI\Microsoft\Boot\memtest.efi')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                    if True:
                        # Description
                        nav4.set_value('Element', REG_SZ, r'Windows Memory Diagnostic')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                    if True:
                        # Preferred locale
                        nav4.set_value('Element', REG_SZ, r'en-US')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                    if True:
                        # Inherit
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings")])
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0xb, '1600000b'))
                    if True:
                        # Allow bad memory access
                        nav4.set_value('Element', REG_BINARY, b'\x01')

            nav2 = nav.create_subkey(alias2guid('resumeloadersettings'))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Application, 0x4, 0x20200004))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                    if True:
                        # Inherit
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings")])

            nav2 = nav.create_subkey(guid_bracket(str(resume_uuid)))
            if True:
                nav3 = nav2.create_subkey('Description')
                if True:
                    nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.WinBootMgr, 0x4, 0x10200004))
                nav3 = nav2.create_subkey('Elements')
                if True:
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                    if True:
                        nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, win_part_uuid))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                    if True:
                        # Application path
                        nav4.set_value('Element', REG_SZ, r'\EFI\Microsoft\Boot\winresume.efi')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                    if True:
                        # Description
                        nav4.set_value('Element', REG_SZ, r'Windows Resume Application')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                    if True:
                        # Preferred locale
                        nav4.set_value('Element', REG_SZ, r'en-US')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                    if True:
                        # Inherit
                        nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("resumeloadersettings")])
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0x60, '16000060'))
                    if True:
                        # Isolated execution context
                        nav4.set_value('Element', REG_BINARY, b'\x01')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.IntegerList, 0x77, '17000077'))
                    if True:
                        # Allowed in memory settings, but 0x15000075 is ???
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x15000075))
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.String, 0x2, '22000002'))
                    if True:
                        # Hiberfile path
                        nav4.set_value('Element', REG_SZ, r'\hiberfil.sys')
                    nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x8, '25000008'))
                    if True:
                        # Boot menu policy
                        nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x1))

        self._hive.commit(self._src)

    def __getitem__(self, guid):
        guid = guid_bracket(guid)
        for o in self.objects:
            if o.guid == guid or knownguids.get(o.guid, [None])[0] == guid:
                return o
        else:
            raise KeyError('No guid ' + guid)

    def __iter__(self):
        return iter(self.objects)

    def __getattr__(self, guid):
        try:
            return self[guid_bracket(guid)]
        except KeyError:
            raise AttributeError('No guid ' + guid)

    def __contains__(self, guid):
        try:
            self[guid]
            return True
        except KeyError:
            return False

    def __hash__(self):
        return hash(frozenset((hash(o) for o in self.objects)))

    def _generate_objects(self):
        if self._nav.exists('/Objects'):
            self._objects = tuple((BCDObject(self, guid) for guid in self._nav.subkeys('/Objects')))
        else:
            self._objects = tuple()


def new_bcd(fname):
    selfDir = os.path.dirname(os.path.realpath(__file__))
    shutil.copy(os.path.join(selfDir, "BCD.minimal"), fname)

    hive = load_hive(fname, True)
    nav = HiveNavigator(hive, hive.root())

    # create "Description"
    nav = nav.create_subkey('Description')
    if True:
        nav.set_value('KeyName', REG_SZ, 'BCD00000000')
        nav.set_value('System', REG_DWORD, 0x1)
        nav.set_value('TreatAsSystem', REG_DWORD, 0x1)

    # create "Objects"
    nav = nav.create_subkey('Objects')
    if True:
        nav2 = nav.create_subkey(alias2guid('emssettings'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
            nav3 = nav2.create_subkey('Elements')
            if True:
                # EMS enabled
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0x20, '16000020'))
                if True:
                    nav4.set_value('Element', REG_BINARY, b'\x00')

        nav2 = nav.create_subkey(alias2guid('dbgsettings'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Integer, 0x11, '15000011'))
                if True:
                    # Debugger type
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x4))

        nav2 = nav.create_subkey(alias2guid('badmemory'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
            nav3 = nav2.create_subkey('Elements')

        nav2 = nav.create_subkey(alias2guid('globalsettings'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Library, 0x0, 0x20100000))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                if True:
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("dbgsettings"), alias2guid("emssettings"), alias2guid("badmemory")])

        nav2 = nav.create_subkey(alias2guid('hypervisorsettings'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Application, 0x3, 0x20200003))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xf3, '250000f3'))
                if True:
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x0))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xf4, '250000f4'))
                if True:
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x1))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xf5, '250000f5'))
                if True:
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 115200))

        nav2 = nav.create_subkey(alias2guid('bootloadersettings'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Application, 0x3, 0x20200003))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                if True:
                    # Inherit
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings"), alias2guid("hypervisorsettings")])

        nav2 = nav.create_subkey(guid_bracket(str(loader_uuid)))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.WinBootMgr, 0x4, 0x10200004))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                if True:
                    # Application device
                    nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, win_part_uuid))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                if True:
                    # Application path
                    nav4.set_value('Element', REG_SZ, r'\windows\system32\winload.efi')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                if True:
                    # Description
                    nav4.set_value('Element', REG_SZ, description)
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                if True:
                    # Preferred locale
                    nav4.set_value('Element', REG_SZ, r'en-US')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                if True:
                    # Inherit
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("bootloadersettings")])
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0x60, '16000060'))
                if True:
                    # Isolated execution context
                    nav4.set_value('Element', REG_BINARY, b'\x01')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.IntegerList, 0x77, '17000077'))
                if True:
                    # Allowed in memory settings, but 0x15000075 is ???
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x15000075))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Device, 0x1, '21000001'))
                if True:
                    # OS device
                    nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, win_part_uuid))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.String, 0x2, '22000002'))
                if True:
                    # System root
                    nav4.set_value('Element', REG_SZ, r'\windows')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Object, 0x3, '23000003'))
                if True:
                    # Associated resume object
                    nav4.set_value('Element', REG_SZ, guid_bracket(str(resume_uuid)))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x20, '25000020'))
                if True:
                    # Nx policy, 0 is opt in
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0xc2, '250000c2'))
                if True:
                    # Boot menu policy, 1 is standard
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x1))

        nav2 = nav.create_subkey(alias2guid('bootmgr'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.FirmwareMgr, 0x2, 0x10100002))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                if True:
                    # Application device
                    nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, efi_part_uuid))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                if True:
                    # Application path
                    nav4.set_value('Element', REG_SZ, r'\EFI\Microsoft\Boot\bootmgfw.efi')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                if True:
                    # Description
                    nav4.set_value('Element', REG_SZ, r'Windows Boot Manager')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                if True:
                    # Preferred locale
                    nav4.set_value('Element', REG_SZ, r'en-US')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                if True:
                    # Inherit
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings")])
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Object, 0x3, '23000003'))
                if True:
                    # Default object
                    nav4.set_value('Element', REG_SZ, guid_bracket(str(loader_uuid)))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Object, 0x6, '23000006'))
                if True:
                    # Resume object
                    nav4.set_value('Element', REG_SZ, guid_bracket(str(resume_uuid)))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.ObjectList, 0x1, '24000001'))
                if True:
                    # Display order
                    nav4.set_value('Element', REG_MULTI_SZ, [guid_bracket(str(loader_uuid))])
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.ObjectList, 0x10, '24000010'))
                if True:
                    # Tools display order
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("memdiag")])
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x4, '25000004'))
                if True:
                    # Timeout, 30 seconds
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 30))

        nav2 = nav.create_subkey(alias2guid('fwbootmgr'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.FirmwareMgr, 0x1, 0x10100001))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.ObjectList, 0x1, '24000001'))
                if True:
                    # Display order
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("bootmgr")])
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x4, '25000004'))
                if True:
                    # Timeout
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0))

        nav2 = nav.create_subkey(alias2guid('memdiag'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.WinBootMgr, 0x5, 0x10200005))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                if True:
                    # Application device
                    nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, efi_part_uuid))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                if True:
                    # Application path
                    nav4.set_value('Element', REG_SZ, r'\EFI\Microsoft\Boot\memtest.efi')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                if True:
                    # Description
                    nav4.set_value('Element', REG_SZ, r'Windows Memory Diagnostic')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                if True:
                    # Preferred locale
                    nav4.set_value('Element', REG_SZ, r'en-US')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                if True:
                    # Inherit
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings")])
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0xb, '1600000b'))
                if True:
                    # Allow bad memory access
                    nav4.set_value('Element', REG_BINARY, b'\x01')

        nav2 = nav.create_subkey(alias2guid('resumeloadersettings'))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Inheritable, ObjectInheritClass.Application, 0x4, 0x20200004))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                if True:
                    # Inherit
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("globalsettings")])

        nav2 = nav.create_subkey(guid_bracket(str(resume_uuid)))
        if True:
            nav3 = nav2.create_subkey('Description')
            if True:
                nav3.set_value('Type', REG_DWORD, create_object_type(ObjectType.Application, ObjectAppType.WinBootMgr, 0x4, 0x10200004))
            nav3 = nav2.create_subkey('Elements')
            if True:
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Device, 0x1, '11000001'))
                if True:
                    nav4.set_value('Element', REG_BINARY, _create_device_value(disk_uuid, win_part_uuid))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x2, '12000002'))
                if True:
                    # Application path
                    nav4.set_value('Element', REG_SZ, r'\EFI\Microsoft\Boot\winresume.efi')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x4, '12000004'))
                if True:
                    # Description
                    nav4.set_value('Element', REG_SZ, r'Windows Resume Application')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.String, 0x5, '12000005'))
                if True:
                    # Preferred locale
                    nav4.set_value('Element', REG_SZ, r'en-US')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.ObjectList, 0x6, '14000006'))
                if True:
                    # Inherit
                    nav4.set_value('Element', REG_MULTI_SZ, [alias2guid("resumeloadersettings")])
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.Boolean, 0x60, '16000060'))
                if True:
                    # Isolated execution context
                    nav4.set_value('Element', REG_BINARY, b'\x01')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Library, ElementFormat.IntegerList, 0x77, '17000077'))
                if True:
                    # Allowed in memory settings, but 0x15000075 is ???
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x15000075))
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.String, 0x2, '22000002'))
                if True:
                    # Hiberfile path
                    nav4.set_value('Element', REG_SZ, r'\hiberfil.sys')
                nav4 = nav3.create_subkey(create_element_type(ElementClass.Application, ElementFormat.Integer, 0x8, '25000008'))
                if True:
                    # Boot menu policy
                    nav4.set_value('Element', REG_BINARY, struct.pack('<Q', 0x1))

    self._hive.commit(self._src)


def _uuid_to_device_id(uuid_val):
    # uuids are encoded with little endian for some parts
    return bytearray(uuid_val.bytes_le)


def _create_device_value(disk_uuid, part_uuid):
    result = bytearray(0x58)
    # type is qualified partition
    result[0x10] = 0x06
    # unknown
    result[0x18] = 0x48
    # partition id
    result[0x20:0x20 + 16] = _uuid_to_device_id(part_uuid)
    result[0x38:0x38 + 16] = _uuid_to_device_id(disk_uuid)
    return bytes(result)

