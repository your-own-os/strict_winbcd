import functools
from .common import guid_bracket
from .hivenavigator import HiveNavigator
from .bcdobject import BCDObject, knownguids


class BCD:

    def __init__(self, src, readonly=True):
        self._nav = HiveNavigator(src, not readonly)
        self._nav.seek('/')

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

    def create(self):
        pass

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

    def _create_description(self):
        node = self.hive.node_add_child(self.root, 'Description')
        self._set_sz(node, 'KeyName', 'BCD00000000')
        self._set_dword(node, 'System', 0x1)
        self._set_dword(node, 'TreatAsSystem', 0x1)


