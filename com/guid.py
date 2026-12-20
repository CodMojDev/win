##################
# GUID.PY
#
# Module declaring
# GUIDs, IIDs and
# CLSIDs.
##################

from typing import TYPE_CHECKING, Iterable

from .. import defbase as defb

from .comdefbase import *

class GUID(CStructure):
    """
    Globally unique identifier structure.
    """

    _fields_ = [("Data1", DWORD), ("Data2", WORD), ("Data3", WORD), ("Data4", BYTE * 8)]
    
    Data1: int
    Data2: int
    Data3: int
    Data4: IArray[int]
    
    def __init__(self, Data1: int = 0, Data2: int = 0, Data3: int = 0, Data4: IArray[int] | Iterable[int] = [0,0,0,0,0,0,0,0]):
        Data4 = (BYTE*8)(*Data4)
        super().__init__(Data1, Data2, Data3, Data4)
    
    @classmethod
    def new(cls):
        guid = cls()
        hr = CoCreateGuid(guid.ref())
        if FAILED(hr): raise COMError(hr)
        
        return guid
    
    def copy(self) -> 'GUID':
        guid = GUID()
        memmove(guid.ref(), self.ref(), self.size())
        return guid
    
    def __repr__(self) -> str:
        return f'<GUID {str(self)}>'
    
    def __str__(self) -> str:
        szGUID = create_unicode_buffer(39) # 32 GUID characters, 4 dashes, 2 curly braces and 1 zero-terminator
        hr = StringFromGUID2(self, szGUID, 39)
        if FAILED(hr): raise COMError(hr)
        
        return szGUID.value
    
    def __bool__(self) -> bool:
        return self != GUID_NULL
    
    def __eq__(self, other: 'GUID') -> bool: 
        if not isinstance(other, GUID):
            return NotImplemented
        
        return IsEqualGUID(self, other)
    
    @classmethod
    def string(cls, guid: str) -> 'GUID':
        instance = cls()
        hr = CLSIDFromString(guid, i_cast(instance.ref(), LPCLSID))
        if FAILED(hr): raise COMError(hr)
        return instance
    
    __hash__ = CStructure.__hash__
    
GUID_NULL = GUID()
REFGUID = PGUID = LPCGUID = LPGUID = GUID.PTR()
    
# GUID functions
@ole32.foreign(BOOL, REFGUID, REFGUID, result_function=bool, intermediate_method=True)
def IsEqualGUID(guid1: GUID, guid2: GUID, **kwargs) -> bool: 
    """
    Determines whether two GUIDs are equal.
    """
    return delegate(guid1.ref(), guid2.ref())
    
@ole_foreign(PGUID)
def CoCreateGuid(pguid: IPointer[GUID]) -> int: 
    """
    Creates a GUID, a unique 128-bit integer used for CLSIDs and interface identifiers.
    """
    
@ole_foreign(REFGUID, LPOLESTR, INT, intermediate_method=True)
def StringFromGUID2(guid: GUID, lpsz: LPOLESTR, cchMax: int, **kwargs) -> int:
    """
    Converts a globally unique identifier (GUID) into a string of printable characters.
    """
    
    return delegate(guid.ref(), lpsz, cchMax)
    
class CLSID(GUID):
    """
    Class identifier structure.
    """
    
    
    @overload
    def __init__(self, clsid: str): ...
    
    @overload
    def __init__(self, progID: str): ...
    
    @overload
    def __init__(self): ...
    
    def __init__(self, value: str | None = None):
        if value is not None:
            if value.count('-') == 4 and len(value) == 36 and all(c in ['0123456789abcdefABCDEF-'] for c in value):
                value = '{' + value +'}'
            if value.startswith('{'):
                hr = CLSIDFromString(value, self.ref())
            else:
                hr = CLSIDFromProgID(value, self.ref())
            
            if FAILED(hr): raise COMError(hr)
                
    def __str__(self) -> str:
        lpsz = LPOLESTR()
        
        hr = StringFromCLSID(self, byref(lpsz))
        if FAILED(hr): raise COMError(hr)
        
        result: str = lpsz.value
        CoTaskMemFree(lpsz)
        
        return result
    
    @property
    def progid(self) -> str:
        lpsz = LPOLESTR()
        
        hr = ProgIDFromCLSID(self, byref(lpsz))
        if FAILED(hr): raise COMError(hr)
        
        result: str = lpsz.value
        CoTaskMemFree(lpsz)
        
        return result
    
    @classmethod
    def from_param(cls, value):
        unknwn = getattr(defb._defb_state, '_unknwn', None)
        if unknwn is None:
            from . import unknwn
            defb._defb_state._unknwn = unknwn
            
        if isinstance(value, type) and issubclass(value, unknwn.COMClass):
            com_class: type[COMClass] = value
            return com_class._clsid_
            
        return value
    
"""
class REFCLSID(CLSID.PTR()):
    @classmethod
    def from_param(cls, value):
        unknwn = getattr(defb._defb_state, '_unknwn', None)
        if unknwn is None:
            from . import unknwn
            defb._defb_state._unknwn = unknwn
            
        if isinstance(value, type) and issubclass(value, unknwn.COMClass):
            com_class: type[COMClass] = value
            return com_class._clsid_.ptr()
            
        return value
"""
REFCLSID = CLSID.PTR()
    
PCLSID = LPCCLSID = LPCLSID = REFCLSID
CLSID_NULL = CLSID()
    
# CLSID Functions
@ole_foreign(LPCOLESTR, LPCLSID)
def CLSIDFromProgID(lpszProgId: str, lpclsid: IPointer[CLSID]) -> int: 
    """
    Looks up a CLSID in the registry, given a ProgID.
    """
    
@ole_foreign(LPCOLESTR, LPCLSID)
def CLSIDFromString(lpsz: str, pclsid: IPointer[CLSID]) -> int: 
    """
    Converts a string generated by the `StringFromCLSID` function back into the original CLSID.
    """
    
@ole_foreign(REFCLSID, POINTER(LPOLESTR), intermediate_method=True)
def StringFromCLSID(clsid: CLSID, lplpsz: IPointer[LPOLESTR], **kwargs) -> int:
    """
    Converts a CLSID into a string of printable characters. Different CLSIDs always convert to different strings.
    """
    return delegate(clsid.ref(), lplpsz)

@ole_foreign(REFCLSID, POINTER(LPOLESTR), intermediate_method=True)
def ProgIDFromCLSID(clsid: CLSID, lplpsz: IPointer[LPOLESTR], **kwargs) -> int:
    """
    Retrieves the ProgID for a given CLSID.
    """
    return delegate(clsid.ref(), lplpsz)

class IID(GUID):
    """
    Interface identifier structure.
    """
    
    def __init__(self, iid: str | None = None):
        if iid is not None:
            if iid.count('-') == 4 and len(iid) == 36 and all(c in ['0123456789abcdefABCDEF-'] for c in iid):
                iid = '{' + iid +'}'
            hr = IIDFromString(iid, self.ref())
            if FAILED(hr): raise COMError(hr)
    
    def __str__(self) -> str: 
        lpsz = LPOLESTR()
        
        hr = StringFromIID(self, byref(lpsz))
        if FAILED(hr): raise COMError(hr)
        
        result: str = lpsz.value
        CoTaskMemFree(lpsz)
        
        return result
    
    @classmethod
    def from_param(cls, value):
        interfacedef = getattr(defb._defb_state, '_interfacedef', None)
        if interfacedef is None:
            from . import interfacedef
            defb._defb_state._interfacedef = interfacedef
            
        if isinstance(value, type) and issubclass(value, interfacedef.COMInterface):
            com_interface: type[COMInterface] = value
            return com_interface._iid_
            
        return super().from_param(value)
   
""" 
class REFIID(IID.PTR()):
    @classmethod
    def from_param(cls, value):
        interfacedef = getattr(defb._defb_state, '_interfacedef', None)
        if interfacedef is None:
            from . import interfacedef
            defb._defb_state._interfacedef = interfacedef
            
        if isinstance(value, type) and issubclass(value, interfacedef.COMInterface):
            com_class: type[COMInterface] = value
            return com_class._iid_.ptr()
            
        return value
"""
REFIID = IID.PTR()
    
PIID = LPCIID = LPIID = REFIID
IID_NULL = IID()
        
@ole_foreign(LPCOLESTR, LPIID)
def IIDFromString(lpsz: str, lpiid: IPointer[IID]) -> int: 
    """
    Converts a string generated by the `StringFromIID` function back into the original interface identifier (IID).
    """
        
@ole_foreign(REFIID, POINTER(LPOLESTR), intermediate_method=True)
def StringFromIID(iid: IID, lplpsz: IPointer[LPOLESTR], **kwargs) -> int:
    """
    Converts an interface identifier into a string of printable characters.
    """
    return delegate(iid.ref(), lplpsz)

class FMTID(GUID):
    pass

if TYPE_CHECKING:
    from .interfacedef import COMInterface
    from .unknwn import COMClass