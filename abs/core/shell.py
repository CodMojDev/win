from win.com.shellcoreinterfacedef import *

class ShellItem:
    """
    Object, representing Shell Item.
    """
    item: IShellItem
    
    def __init__(self, item: IShellItem):
        self.item = item
        self.item.AddRef()
    
    @property
    def parent(self) -> TUnion['ShellItem', None]:
        psi = IShellItem.NULL()
        hr = self.item.GetParent(byref(psi))
        if FAILED(hr):
            return None
        return ShellItem(psi.contents)
    
    def name(self, sigdn: int) -> str:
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
    
    def __del__(self):
        self.item.Release()