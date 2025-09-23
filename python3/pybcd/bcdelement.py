
from .common import *
from .elements import *
from .bcddevice import BCDDevice
        
class BCDElement:
    obj = None
    _type = None
    _changed = False
    _identifier = None
    _enum = None
    _value = None
    fmt = None
    
    def __init__(self, obj, type):
        self.obj = obj
        self._type = type
        self._type_info = element_info(self._type)
        self.fmt = self._type_info[1]
        self._enum = None
        self._value = None

    def __hash__(self):
        return hash((self._type, tuple(self.value)))

    def __str__(self):
        return 'BCDElement<%s=%s>' % (self.identifier, str(self.value))

    def __repr__(self):
        return str(self)

    def _find_identifier(self):
        self._identifier = None
        self._enum = None
        
        cls, fmt, subtype = self._type_info
        
        v = None
        
        if cls == ElementClass.Application:
            v = alias_dict[cls][self.obj._type_info[2]].get(subtype)
        else:
            v = alias_dict[cls].get(subtype)
        
        if v is None:
            v = (fmt, 'custom:%x' % int(self._type, 16))
        elif len(v) == 3:
            self._enum = v[2]
        
        self._identifier = v[1]
 
    def _load_value(self):
        self._value = self.obj._nav.value('Element', path='Elements/' + self._type)

    @property
    def identifier(self):
        if self._identifier is None:
            self._find_identifier()
        return self._identifier

    @property
    def value(self):
        if self._value is None:
            self._load_value()
        
        return element_transform[self._type_info[1]][1](self._value)

                                                             
    @value.setter
    def value(self, val):
        raise NotImplementedError('value setting not done yet')
        if self.name in element_transform:
            v = element_transform[self.name][0](self, val)
        else:
            v = val
        self._value = v





# END OF LINE.
