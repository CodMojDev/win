"""++

Copyright (c) Microsoft Corporation.  All rights reserved.

Module Name:

    basetsd.h

Abstract:

    Type definitions for the basic sized types.

Author:

Revision History:

--"""

from . import cpreproc

from ctypes import (pointer as _pointer, 
                    create_string_buffer as _create_string_buffer, 
                    create_unicode_buffer as _create_unicode_buffer)

from ctypes import *
from .defbase import *
from typing import TYPE_CHECKING, Self, Generic
from .defbase import ICData, CArgObject

#
# type definitions for independence from ctypes.wintypes
#

if TYPE_CHECKING:
    from _typeshed import ReadableBuffer, WriteableBuffer
    
    class ISimpleCData_meta(type(ICData)):
        def from_address(cls: type[Self], value: int) -> Self: ...
        def from_buffer(cls: type[Self], obj: WriteableBuffer, offset: int = 0) -> Self: ...
        def from_buffer_copy(cls: type[Self], buffer: ReadableBuffer, offset: int = 0) -> Self: ...
        def from_param(cls: type[Self], value: Any) -> Self | CArgObject: ...
        def in_dll(cls: type[Self], dll: CDLL, name: str) -> Self: ...
        
        def __mul__(cls: type[WT], value: int) -> type[IArray[WT]]: ...
        def __rmul__(cls: type[WT], value: int) -> type[IArray[WT]]: ...
    
    class ISimpleCData(ICData, Generic[WT], metaclass=ISimpleCData_meta):
        value: WT
        
        def __init__(self, value: WT = ...) -> None: ...
        def __ctypes_from_outparam__(self, /) -> WT: ...
    
    class IIntCData_meta(type(ISimpleCData)):
        def __mul__(cls, value: int) -> type[IArray[int]]: ...
        def __rmul__(cls, value: int) -> type[IArray[int]]: ...
    
    class IIntCData(ISimpleCData[int], metaclass=IIntCData_meta): ...
    
    class IFloatCData_meta(type(ISimpleCData)):
        def __mul__(cls, value: int) -> type[IArray[float]]: ...
        def __rmul__(cls, value: int) -> type[IArray[float]]: ...
    
    class IFloatCData(ISimpleCData[int], metaclass=IFloatCData_meta): ...
    
    class IBytesCData_meta(type(ISimpleCData)):
        def __mul__(cls, value: int) -> type[IArray[bytes]]: ...
        def __rmul__(cls, value: int) -> type[IArray[bytes]]: ...
    
    class IBytesCData(ISimpleCData[int], metaclass=IBytesCData_meta): ...
    
    class IStrCData_meta(type(ISimpleCData)):
        def __mul__(cls, value: int) -> type[IArray[str]]: ...
        def __rmul__(cls, value: int) -> type[IArray[str]]: ...
    
    class IStrCData(ISimpleCData[int], metaclass=IStrCData_meta): ...
    
    class BYTE(IIntCData): ...
    class WORD(IIntCData): ...
    class DWORD(IIntCData): ...
    class CHAR(IBytesCData): ...
    class WCHAR(IStrCData): ...
    class UINT(IIntCData): ...
    class INT(IIntCData): ...
    class DOUBLE(IFloatCData): ...
    class FLOAT(IFloatCData): ...
    class BOOLEAN(IIntCData): ...
    class BOOL(IIntCData): ...
    class ULONG(IIntCData): ...
    class LONG(IIntCData): ...
    class USHORT(IIntCData): ...
    class SHORT(IIntCData): ...
    class LARGE_INTEGER(IIntCData): ...
    class ULARGE_INTEGER(IIntCData): ...
    class LPVOID(IIntCData): ...
    class LPCVOID(IIntCData): ...
    class HANDLE(IIntCData): ...
    class WPARAM(IIntCData): ...
    class LPARAM(IIntCData): ...
else:
    BYTE = c_ubyte
    WORD = c_ushort
    DWORD = c_ulong
    CHAR = c_char
    WCHAR = c_wchar
    UINT = c_uint
    INT = c_int
    DOUBLE = c_double
    FLOAT = c_float
    BOOLEAN = BYTE
    BOOL = c_long
    ULONG = c_ulong
    LONG = c_long
    USHORT = c_ushort
    SHORT = c_short
    LARGE_INTEGER = c_longlong
    ULARGE_INTEGER = c_ulonglong
    LPCVOID = LPVOID = c_void_p
    if sizeof(c_void_p) == 4:
        WPARAM = c_ulong
        LPARAM = c_long
    else:
        WPARAM = c_ulonglong
        LPARAM = c_longlong
    HANDLE = c_void_p
ATOM = WORD
LANGID = WORD
COLORREF = DWORD
LGRPID = DWORD
LCTYPE = DWORD
LCID = DWORD
HACCEL = HANDLE
HBITMAP = HANDLE
HBRUSH = HANDLE
HCOLORSPACE = HANDLE
HCURSOR = HANDLE
HDC = HANDLE
HDESK = HANDLE
HDWP = HANDLE
HENHMETAFILE = HANDLE
HFONT = HANDLE
HGDIOBJ = HANDLE
HGLOBAL = HANDLE
HHOOK = HANDLE
HICON = HANDLE
HINSTANCE = HANDLE
HKEY = HANDLE
HKL = HANDLE
HLOCAL = HANDLE
HMENU = HANDLE
HMETAFILE = HANDLE
HMODULE = HANDLE
HMONITOR = HANDLE
HPALETTE = HANDLE
HPEN = HANDLE
HRGN = HANDLE
HRSRC = HANDLE
HSTR = HANDLE
HTASK = HANDLE
HWINSTA = HANDLE
HWND = HANDLE
SC_HANDLE = HANDLE
SERVICE_STATUS_HANDLE = HANDLE
MAX_PATH = 260
HRESULT = LONG

class RECT(CStructure):
    _fields_ = [
        ('left', LONG),
        ('top', LONG),
        ('right', LONG),
        ('bottom', LONG)
    ]
    left: int
    top: int
    right: int
    bottom: int

RECTL = RECT
    
class SMALL_RECT(CStructure):
    _fields_ = [('Left', SHORT),
                ('Top', SHORT),
                ('Right', SHORT),
                ('Bottom', SHORT)]
    Left: int
    Top: int
    Right: int
    Bottom: int
tagSMALL_RECT = SMALL_RECT

class COORD(CStructure):
    _fields_ = [('X', SHORT), ('Y', SHORT)]
    X: int
    Y: int
tagCOORD = COORD

class POINT(CStructure):
    _fields_ = [("x", LONG),
                ("y", LONG)]
    x: int
    y: int
tagPOINT = POINTL = POINT

class SIZE(CStructure):
    _fields_ = [("cx", LONG),
                ("cy", LONG)]
    cx: int
    cy: int
tagSIZE = SIZEL = SIZE

class MSG(CStructure):
    _fields_ = [("hWnd", HWND),
                ("message", UINT),
                ("wParam", WPARAM),
                ("lParam", LPARAM),
                ("time", DWORD),
                ("pt", POINT)]
    hWnd: int
    message: int
    wParam: int
    lParam: int
    time: int
    pt: POINT

_PWCH = PTRD(WCHAR)
_PCH = PTRD(CHAR)

if TYPE_CHECKING:
    class LPWSTR(IStrCData):
        def __getitem__(self, i: int) -> str: ...
        def __setitem__(self, i: int, c: str): ...
    class LPSTR(IBytesCData):
        def __getitem__(self, i: int) -> str: ...
        def __setitem__(self, i: int, c: bytes): ...
else:
    class LPWSTR(c_wchar_p):
        from_param = c_wchar_p.from_param
        
        def __getitem__(self, i: int) -> str:
            return i_cast(addressof(self), _PWCH)[i]
        
        def __setitem__(self, i: int, c: str):
            i_cast(addressof(self), _PWCH)[i] = c
        
    class LPSTR(c_char_p):
        from_param = c_char_p.from_param
        
        def __getitem__(self, i: int) -> int:
            return i_cast(addressof(self), _PCH)[i][0]
        
        def __setitem__(self, i: int, c: bytes):
            i_cast(addressof(self), _PCH)[i] = c

LPCOLESTR = LPOLESTR = OLESTR = LPCWSTR = LPWSTR
LPCSTR = LPSTR

#
#  File System time stamps are represented with the following structure:
#

class FILETIME(CStructure):
    _fields_ = [
        ("dwLowDateTime", DWORD),
        ("dwHighDateTime", DWORD)
    ]
    
    dwLowDateTime:  int
    dwHighDateTime: int
    
_FILETIME = FILETIME
cpreproc.define("_FILETIME_")

class WIN32_FIND_DATAA(CStructure):
    _fields_ = [("dwFileAttributes", DWORD),
                ("ftCreationTime", FILETIME),
                ("ftLastAccessTime", FILETIME),
                ("ftLastWriteTime", FILETIME),
                ("nFileSizeHigh", DWORD),
                ("nFileSizeLow", DWORD),
                ("dwReserved0", DWORD),
                ("dwReserved1", DWORD),
                ("cFileName", CHAR * MAX_PATH),
                ("cAlternateFileName", CHAR * 14)]

class WIN32_FIND_DATAW(CStructure):
    _fields_ = [("dwFileAttributes", DWORD),
                ("ftCreationTime", FILETIME),
                ("ftLastAccessTime", FILETIME),
                ("ftLastWriteTime", FILETIME),
                ("nFileSizeHigh", DWORD),
                ("nFileSizeLow", DWORD),
                ("dwReserved0", DWORD),
                ("dwReserved1", DWORD),
                ("cFileName", WCHAR * MAX_PATH),
                ("cAlternateFileName", WCHAR * 14)]

from typing import overload, Any, Type

LPBOOL = PBOOL = PTR(BOOL)
PBOOLEAN = LPBOOLEAN = PTR(BOOLEAN)
LPBYTE = PBYTE = PTR(BYTE)
PCHAR = LPCHAR = LPSTR
LPCOLORREF = PTR(COLORREF)
LPDWORD = PDWORD = PTR(DWORD)
LPFLOAT = PFLOAT = PTR(FLOAT)
LPHANDLE = PHANDLE = PTR(HANDLE)
PHKEY = PTR(HKEY)
LPHKL = PHKL = PTR(HKL)
LPINT = PINT = PTR(INT)
PLARGE_INTEGER = PTR(LARGE_INTEGER)
PLCID = PTR(LCID)
LPLONG = PLONG = PTR(LONG)
LPMSG = PMSG = PTR(MSG)
LPPOINT = PPOINT = PTR(POINT)
PPOINTL = PTR(POINTL)
LPRECT = LPCRECT = PRECT = PTR(RECT)
LPRECTL = LPCRECTL = PRECTL = PTR(RECTL)
LPSC_HANDLE = PTR(SC_HANDLE)
PSHORT = LPSHORT = LPCSHORT = PTR(SHORT)
LPSIZE = LPCSIZE = PSIZE = PTR(SIZE)
LPSIZEL = LPCSIZEL = PSIZEL = PTR(SIZEL)
PSMALL_RECT = LPSMALL_RECT = PTR(SMALL_RECT)
LPUINT = PUINT = PTR(UINT)
PULARGE_INTEGER = PTR(ULARGE_INTEGER)
PULONG = LPULONG = PTR(ULONG)
PUSHORT = LPUSHORT = PTR(USHORT)
PWCHAR = PTR(WCHAR)
LPWORD = PWORD = PTR(WORD)
PDOUBLE = LPDOUBLE = PTR(DOUBLE)
LPWIN32_FIND_DATAA = PTR(WIN32_FIND_DATAA)
LPWIN32_FIND_DATAW = PTR(WIN32_FIND_DATAW)
PFILETIME = POINTER(FILETIME)
LPFILETIME = PFILETIME

import sys

def pointer(obj: WT) -> IPointer[WT]: ...
def create_string_buffer(init: int | bytes, size: int | None = None) -> ICharArray: ...
def create_unicode_buffer(init: int | str, size: int | None = None) -> IWideCharArray: ...

if not TYPE_CHECKING:
    pointer = _pointer
    create_string_buffer = _create_string_buffer
    create_unicode_buffer = _create_unicode_buffer

if cpreproc.pragma_once("_BASETSD_H_"):
    if TYPE_CHECKING:
        class INT8(IIntCData): ...
        class INT16(IIntCData): ...
        class INT32(IIntCData): ...
        class INT64(IIntCData): ...
        class UINT8(IIntCData): ...
        class UINT16(IIntCData): ...
        class UINT32(IIntCData): ...
        class UINT64(IIntCData): ...
        class LONGLONG(IIntCData): ...
        class ULONGLONG(IIntCData): ...
    else:
        INT8 = c_int8
        INT16 = c_int16
        INT32 = c_int32
        INT64 = c_int64
        UINT8 = c_uint8
        UINT16 = c_uint16
        UINT32 = c_uint32
        UINT64 = c_uint64
        LONGLONG = c_longlong
        ULONGLONG = c_ulonglong
    PINT8 = POINTER(INT8)
    PINT16 = POINTER(INT16)
    PINT32 = POINTER(INT32)
    PINT64 = POINTER(INT64)
    PUINT8 = POINTER(UINT8)
    PUINT16 = POINTER(UINT16)
    PUINT32 = POINTER(UINT32)
    PUINT64 = POINTER(UINT64)
    
    LONG32 = INT
    PLONG32 = PINT
    
    ULONG32 = UINT
    PULONG32 = PUINT
    
    DWORD32 = UINT
    PDWORD32 = PUINT
    
    MAXLONGLONG = 0x7fffffffffffffff

    ADDRESS_TAG_BIT = 0x40000000000

    PLONGLONG = PTR(LONGLONG)
    PULONGLONG = PTR(ULONGLONG)

    SHANDLE_PTR = INT64
    HANDLE_PTR = INT64

    UHALF_PTR = UINT
    PUHALF_PTR = PUINT

    HALF_PTR = INT
    PHALF_PTR = PINT

    def HandleToULong(h: int) -> int:
        return ULONG(PtrUtil.get_address(h)).value
    def HandleToLong(h: int) -> int:
        return LONG(PtrUtil.get_address(h)).value
    
    def ULongToHandle(ul: int) -> int:
        return PtrUtil.get_address(ul)
    def LongToHandle(h: int) -> int:
        return PtrUtil.get_address(h)
    
    def PtrToUlong(p: int) -> int:
        return ULONG(PtrUtil.get_address(p)).value
    def PtrToLong(p: int) -> int:
        return LONG(PtrUtil.get_address(p)).value
    
    def PtrToUint(p: int) -> int:
        return UINT(PtrUtil.get_address(p)).value
    def PtrToInt(p: int) -> int:
        return INT(PtrUtil.get_address(p)).value
    
    def PtrToUshort(p: int) -> int:
        return USHORT(PtrUtil.get_address(p)).value
    def PtrToShort(p: int) -> int:
        return SHORT(PtrUtil.get_address(p)).value
    
    def IntToPtr(i: int) -> int:
        return PtrUtil.get_address(i)
    def UIntToPtr(i: int) -> int:
        return PtrUtil.get_address(i)

    def LongToPtr(i: int) -> int:
        return PtrUtil.get_address(i)
    def ULongToPtr(i: int) -> int:
        return PtrUtil.get_address(i)

    LONG64 = INT64
    PLONG64 = POINTER(LONG64)
    
    ULONG64 = UINT64
    PULONG64 = POINTER(ULONG64)
    
    DWORD64 = ULONG64
    PDWORD64 = PULONG64

    if cpreproc.ifdef("_WIN64"): # 64-bit
        INT_PTR   = INT64
        PINT_PTR  = PINT64
        UINT_PTR  = UINT64
        PUINT_PTR = PUINT64
        LONG_PTR  = INT64
        PLONG_PTR = PINT64
        ULONG_PTR = UINT64
        PULONG_PTR = PUINT64
        UHALF_PTR = UINT64  # or c_uint32 depending on definition
        PHALF_PTR = PINT
        SIZE_T    = UINT64
        SSIZE_T   = INT64
        PSIZE_T   = PUINT64
        PSSIZE_T  = PINT64
        DWORD_PTR = UINT64
        PDWORD_PTR = PUINT64
    else: # 32-bit
        INT_PTR   = INT
        PINT_PTR  = PINT
        UINT_PTR  = UINT
        PUINT_PTR = PUINT
        LONG_PTR  = LONG
        PLONG_PTR = PLONG
        ULONG_PTR = ULONG
        PULONG_PTR = PULONG
        UHALF_PTR = UINT
        PHALF_PTR = PINT
        SIZE_T    = UINT
        SSIZE_T   = INT
        PSIZE_T   = PUINT
        PSSIZE_T  = PINT
        DWORD_PTR = UINT
        PDWORD_PTR = PUINT
    
    MAXUINT_PTR = UINT_PTR(~0).value
    MAXINT_PTR = UINT_PTR(MAXUINT_PTR >> 1).value
    MININT_PTR = INT_PTR(~MAXINT_PTR).value
    
    MAXULONG_PTR = ULONG_PTR(~0).value
    MAXLONG_PTR = ULONG_PTR(MAXULONG_PTR >> 1).value
    MINLONG_PTR = LONG_PTR(~MAXLONG_PTR).value
    
    MAXUHALF_PTR = UHALF_PTR(~0).value
    MAXHALF_PTR = UHALF_PTR(MAXUHALF_PTR >> 1).value
    MINHALF_PTR = HALF_PTR(~MAXHALF_PTR).value
    
    KAFFINITY = ULONG_PTR
    PKAFFINITY = PULONG_PTR
