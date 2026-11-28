from win.winnt import *
from .absutils import script_relative
from win import cpreproc
from win.processthreadsapi import *
from win.defbase_errordef import *
from win.defbase import FUNCFLAG_CDECL, FUNCFLAG_PYTHONAPI, FUNCFLAG_STDCALL
import traceback
import types
from win import _defbase_ctypinit

if cpreproc.defined('_M_IX86'):
    detours = W_WinDLL(script_relative('data/detours-x86.dll'))
elif cpreproc.defined('_M_AMD64'):
    detours = W_WinDLL(script_relative('data/detours-x64.dll'))
else:
    raise RuntimeError('Unsupported Processor architecture.')

PF_DETOUR_ENUMERATE_EXPORT_CALLBACK = CALLBACK(BOOL, PVOID, ULONG, LPCSTR, PVOID)
PF_DETOUR_IMPORT_FILE_CALLBACK = CALLBACK(BOOL, PVOID, HMODULE, LPCSTR)
PF_DETOUR_IMPORT_FUNC_CALLBACK = CALLBACK(BOOL, PVOID, DWORD, LPCSTR, PVOID)
PF_DETOUR_IMPORT_FUNC_CALLBACK_EX = CALLBACK(BOOL, PVOID, DWORD, LPCSTR, PLPVOID)

_WT_DETOUR_CALLABLE = TypeVar('_WT_DETOUR_CALLABLE', bound=Callable)

class DETOUR_TRAMPOLINE(CStructure):
    _fields_ = []
PDETOUR_TRAMPOLINE = PTR(DETOUR_TRAMPOLINE)

@detours.foreign(LONG, PLPVOID, PVOID)
def DetourAttach(ppPointer: IPointer[PVOID], pDetour: WT_ADDRLIKE) -> int: ...

@detours.foreign(LONG, PLPVOID, PVOID, PTR(PDETOUR_TRAMPOLINE), PLPVOID, PLPVOID)
def DetourAttachEx(ppPointer: IPointer[PVOID], pDetour: WT_ADDRLIKE, ppRealTrampoline: IDoublePtr[DETOUR_TRAMPOLINE], ppRealTarget: IPointer[PVOID], ppRealDetour: IPointer[PVOID]) -> int: ...

@detours.foreign(LONG, PLPVOID, PVOID)
def DetourDetach(ppPointer: IPointer[PVOID], pDetour: WT_ADDRLIKE) -> int: ...

@detours.foreign(LONG)
def DetourTransactionAbort() -> int: ...

@detours.foreign(LONG)
def DetourTransactionBegin() -> int: ...

@detours.foreign(LONG)
def DetourTransactionCommit() -> int: ...

@detours.foreign(LONG, PTR(PLPVOID))
def DetourTransactionCommitEx(pppFailedPointer: IDoublePtr[PVOID]) -> int: ...

@detours.foreign(LONG, HANDLE)
def DetourUpdateThread(hThread: WT_HANDLE) -> int: ...

@detours.foreign(BOOL, BOOL)
def DetourSetIgnoreTooSmall(fIgnore: int) -> int: ...

@detours.foreign(BOOL, BOOL)
def DetourSetRetainRegions(fRetain: int) -> int: ...

@detours.foreign(PVOID, PVOID)
def DetourSetSystemRegionLowerBound(pSystemRegionLowerBound: WT_ADDRLIKE) -> int: ...

@detours.foreign(PVOID, PVOID)
def DetourSetSystemRegionUpperBound(pSystemRegionUpperBound: WT_ADDRLIKE) -> int: ...

@detours.foreign(BOOL, HMODULE, BOOL)
def DetourSetCodeModule(hModule: WT_HANDLE, fLimitReferencesToModule: int) -> int: ...

@detours.foreign(PVOID, PVOID, PLPVOID)
def DetourCodeFromPointer(pPointer: WT_ADDRLIKE, ppGlobals: IPointer[PVOID]) -> int: ...

@detours.foreign(PVOID, PVOID, PLPVOID, PVOID, PLPVOID, PLONG)
def DetourCopyInstruction(pDst: WT_ADDRLIKE, ppDstPool: IPointer[PVOID], pSrc: WT_ADDRLIKE, ppTarget: IPointer[PVOID], plExtra: IPointer[LONG]) -> int: ...

@detours.foreign(PVOID, LPCSTR, LPCSTR)
def DetourFindFunction(pszModule: WT_LPSTR, pszFunction: WT_LPSTR) -> int: ...

@detours.foreign(HMODULE, HMODULE)
def DetourEnumerateModules(hModuleLast: WT_HANDLE) -> int: ...

@detours.foreign(BOOL, HMODULE, PVOID, PF_DETOUR_ENUMERATE_EXPORT_CALLBACK)
def DetourEnumerateExports(hModule: WT_HANDLE, pContext: WT_ADDRLIKE, pfExport: FARPROC) -> int: ...

@detours.foreign(BOOL, HMODULE, PVOID, PF_DETOUR_IMPORT_FILE_CALLBACK)
def DetourEnumerateImports(hModule: WT_HANDLE, pContext: WT_ADDRLIKE, pfImportFile: FARPROC) -> int: ...

@detours.foreign(BOOL, HMODULE, PVOID, PF_DETOUR_IMPORT_FILE_CALLBACK, PF_DETOUR_IMPORT_FUNC_CALLBACK_EX)
def DetourEnumerateExports(hModule: WT_HANDLE, pContext: WT_ADDRLIKE, pfImportFile: FARPROC, pfImportFuncEx: FARPROC) -> int: ...

@detours.foreign(HMODULE, PVOID)
def DetourGetContainingModule(pvAddr: WT_ADDRLIKE) -> int: ...

@detours.foreign(PVOID, PVOID)
def DetourGetEntryPoint(pvAddr: WT_ADDRLIKE) -> int: ...

@detours.foreign(ULONG, PVOID)
def DetourGetModuleSize(pvAddr: WT_ADDRLIKE) -> int: ...

@detours.foreign(PVOID, HMODULE, REFGUID, PDWORD)
def DetourFindPayload(hModule: WT_HANDLE, rguid: IPointer[GUID], pcbData: IPointer[DWORD]) -> int: ...

@detours.foreign(PVOID, REFGUID, PDWORD)
def DetourFindPayloadEx(rguid: IPointer[GUID], pcbData: IPointer[DWORD]) -> int: ...

@detours.foreign(BOOL)
def DetourIsHelperProcess() -> int: ...

@detours.foreign(BOOL)
def DetourRestoreAfterWith() -> int: ...

class Detours:
    class InternalHook(PVOID):
        _callable: IFunction
        _value: int
        
        def __init__(self, callable: IFunction, value: WT_ADDRLIKE):
            super().__init__(PtrUtil.get_address(value))
            self._value = self.value
            self._callable = callable
        
        def __call__(self, *args, **kwargs) -> Any:
            if self._value != self.value:
                self._value = self.value
                self._callable = i_cast(self.value, type(self._callable))
            return self._callable(*args, **kwargs)
    
    class Transaction:
        _HOOKS: ClassVar[list[tuple[int, int, 'Detours.InternalHook']]] = []
        
        def __enter__(self):
            code = DetourTransactionBegin()
            if code != 0:
                raise WinException(code)
            code = DetourUpdateThread(GetCurrentThread())
            if code != 0:
                DetourTransactionAbort()
                raise WinException(code)
            return self
        
        def _make_tb(self) -> types.TracebackType:
            tb = None
            depth = 1
            while True:
                try:
                    frame = sys._getframe(depth)
                except ValueError:
                    break
                tb = types.TracebackType(tb, frame, frame.f_lasti, frame.f_lineno)
                depth += 1
            return tb
        
        def __exit__(self, exc_type, exc, tb):
            if exc_type is not None:
                code = DetourTransactionAbort()
                if code != 0:
                    error = WinException(code)
                    error.__traceback__ = self._make_tb()
                    error.__context__ = exc
                    traceback.print_exception(WinException, error, error.__traceback__)
                else:
                    traceback.print_exception(exc_type, exc, tb)
            else:
                code = DetourTransactionCommit()
                if code != 0:
                    error = WinException(code)
                    traceback.print_exception(WinException, error, self._make_tb())
            return True
        
        def attach(self, to: _WT_DETOUR_CALLABLE | IFunction, value: _WT_DETOUR_CALLABLE | IFunction) -> _WT_DETOUR_CALLABLE | IFunction:
            """
            Attach Detours hook to function.
            """
            try:
                to = foreign_to_ifunction(to)
            except: pass
            try:
                value = foreign_to_ifunction(value)
            except: pass
            address = Detours.InternalHook(None, PtrUtil.get_address(to))
            code = DetourAttach(byref(address), PtrUtil.get_address(value))
            if code != 0:
                raise WinException(code)
            if to._flags_ == FUNCFLAG_CDECL:
                result = i_cast(address, CDECL(to.restype, *to.argtypes))
            elif to._flags_ == FUNCFLAG_PYTHONAPI:
                result = i_cast(address, PYFUNCTYPE(to.restype, *to.argtypes))
            elif to._flags_ == FUNCFLAG_STDCALL:
                result = i_cast(address, WINAPI(to.restype, *to.argtypes))
            else:
                raise RuntimeError('Invalid Function flag.')
            address._callable = result
            self._HOOKS.append((PtrUtil.get_address(to), PtrUtil.get_address(value), address))
            return address
        
        def detach(self, to: _WT_DETOUR_CALLABLE | IFunction, value: _WT_DETOUR_CALLABLE | IFunction) -> _WT_DETOUR_CALLABLE | IFunction:
            try:
                to = foreign_to_ifunction(to)
            except: pass
            try:
                value = foreign_to_ifunction(value)
            except: pass
            attached = None
            for i, (attached_to, attached_value, hook) in enumerate(self._HOOKS):
                if (attached_to == PtrUtil.get_address(to) and
                    attached_value == PtrUtil.get_address(value)):
                    attached = hook
                    break
            if attached is None:
                raise ValueError('Unknown Attachment function/Patched function.')
            self._HOOKS.pop(i)
            code = DetourDetach(byref(attached), PtrUtil.get_address(value))
            if code != 0:
                raise WinException(code)
            return attached