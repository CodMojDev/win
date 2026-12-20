from win.com.shellcoreinterfacedef import *
from win.com.comtl.baseface import *

class ShellItem:
    """
    Object, representing Shell Item.
    """
    item: IShellItem
    
    def __init__(self, item: IShellItem | IPointer[IShellItem]):
        self.item = TlHoldInterfaceEx(item, False)
        TlAddRefGuardMultiEx(self, self.item)
    
    @property
    def parent(self) -> TUnion[Self, None]:
        psi = IShellItem.NULL()
        hr = self.item.GetParent(byref(psi))
        if FAILED(hr):
            return None
        return ShellItem(psi.contents)
    
    def name(self, sigdn: int = SIGDN_NORMALDISPLAY) -> str:
        """
        Get the Display Name.
        """
        pszName = LPWSTR()
        hr = self.item.GetDisplayName(sigdn, byref(pszName))
        if FAILED(hr):
            raise COMError(hr)
        name = pszName.value
        CoTaskMemFree(pszName)
        return name
    
    def attributes(self, mask: int = SFGAO_STORAGECAPMASK) -> int:
        """
        Get the attributes.
        """
        attributes = SFGAOF()
        hr = self.item.GetAttributes(mask, byref(attributes))
        if FAILED(hr):
            raise COMError(hr)
        return attributes.value
        
    @classmethod
    def from_array(cls, array: IShellItemArray | IPointer[IShellItemArray]) -> list[Self]:
        array = TlGetInterface(array)
        enumerator = IEnumShellItems.NULL()
        hr = array.EnumItems(byref(enumerator))
        if FAILED(hr):
            raise COMError(hr)
        iterator = TL_ITERATOR[IPointer[IShellItem]](enumerator)
        return [ShellItem(item) for item in iterator]
    
    @classmethod
    def from_dataobject(cls, dataobject: IDataObject | IPointer[IDataObject]) -> list[Self]:
        array = IShellItemArray.NULL()
        hr = SHCreateShellItemArrayFromDataObject(TlGetInterfacePtr(dataobject), IShellItemArray.iid(), byref(array))
        if FAILED(hr):
            raise COMError(hr)
        return cls.from_array(array)