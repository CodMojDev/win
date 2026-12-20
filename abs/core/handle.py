# Win32 errors stringification and WinException
from win.defbase_errordef import *
from win.errhandlingapi import *

# WinAPI header files
from win.namedpipeapi import *
from win.handleapi import *
from win.synchapi import *
from win.fileapi import *
from win.winuser import *
from win.wingdi import *
from win.winnt import *

# Win DEFB Allocator API
from win.defbase_allocator import *

# WinAbs I/O API
from .io import *

# WinAbs utilities
from .absutils import *

# WinAbs controllable value
from .controllable import *

# WinAbs color API
from .color import *

# WinAbs geometric definitions
from .geom import *

# Date convert utility
import datetime

if TYPE_CHECKING:
    from _typeshed import ReadableBuffer

class BitGroup:
    value: int
    
    def __init__(self, value: int):
        self.value = value
        
    def add(self, *bits: int):
        value = self.value
        for bit in bits:
            value |= bit
        self.value = value
        
    def remove(self, *bits: int):
        value = self.value
        for bit in bits:
            value &= ~bit
        self.value = value
        
    def has(self, *bits: int) -> bool:
        bit = 0
        for i in bits:
            bit |= i
        return (self.value & bit) != 0
    
    def __and__(self, bit: int) -> 'BitGroup':
        return BitGroup(self.value & bit)
    
    def __iand__(self, bit: int) -> 'BitGroup':
        self.value &= bit
        return self
    
    def __xor__(self, bit: int) -> 'BitGroup':
        return BitGroup(self.value ^ bit)
    
    def __ixor__(self, bit: int) -> 'BitGroup':
        self.value ^= bit
        return self
    
    def __or__(self, bit: int) -> 'BitGroup':
        return BitGroup(self.value | bit)
    
    def __ior__(self, bit: int) -> 'BitGroup':
        self.value |= bit
        return self
    
    def __int__(self) -> int:
        return self.value
    
    def __lshift__(self, bit: int) -> 'BitGroup':
        return BitGroup(self.value << bit)
    
    def __ilshift__(self, bit: int) -> 'BitGroup':
        self.value <<= bit
        return self
    
    def __rshift__(self, bit: int) -> 'BitGroup':
        return BitGroup(self.value >> bit)
    
    def __irshift__(self, bit: int) -> 'BitGroup':
        self.value >>= bit
        return self
    
    def test(self, mapping: dict[int, str]) -> list[str]:
        result = []
        for k, v in mapping.items():
            if self.value & k: result.append(v)
        return result

class Sentinel: pass

def _COLOR_TO_BGR(x: int | Color.IConvertibleColor) -> int:
    if isinstance(x, Color.IConvertibleColor):
        return x.bgr().value
    return x

class GDIObjectHandle(Handle):
    def close(self):
        DeleteObject(self)
        self._closed = True
        
    @classmethod
    def stock(cls, type: int) -> Self:
        """
        Get the GDI stock object.
        """
        
        instance = cls.foreign_owner(GetStockObject(type))
        if not instance.value:
            raise WinException()
        return instance
    
    @property
    def type(self) -> int:
        return GetObjectType(self)
    
    @property
    def object(self):
        object_type = self.type
        if object_type == OBJ_BITMAP:
            bm = BitmapDesc()
            if not GetObject(self, sizeof(bm), bm.ref()):
                raise WinException()
            return bm
        elif object_type == OBJ_EXTPEN:
            elp = EXTLOGPEN()
            if not GetObject(self, sizeof(elp), elp.ref()):
                raise WinException()
            return elp
        elif object_type == OBJ_PEN:
            lp = LOGPEN()
            if not GetObject(self, sizeof(lp), lp.ref()):
                raise WinException()
            return lp
        elif object_type == OBJ_BRUSH:
            lb = LOGBRUSH()
            if not GetObject(self, sizeof(lb), lb.ref()):
                raise WinException()
            return lb
        elif object_type == OBJ_FONT:
            lf = LOGFONTW()
            if not GetObject(self, sizeof(lf), lf.ref()):
                raise WinException()
            return lf
        
    @classmethod
    def framework(cls, index: int) -> Self:
        """
        Get the Framework-setted GDI object.
        """
        return FrameworkObjectManager.get(index)
        
# duplication shortcut for not to write GDIObjectHandle.stock for unknown stock object types
class StockObject(GDIObjectHandle):
    """
    Stock object class.
    """
    
    def __init__(self, type: int):
        hObject = GetStockObject(type)
        if not hObject:
            raise WinException()
        super().__init__(hObject)
    
    def close(self):
        self._closed = True

@gdi32.foreign(BOOL, HDC, ULONG, PVOID)
def GdiDrawStream(hdc: int, size: int, pDS: WT_ADDRLIKE) -> int: ...

DS_TRUESIZE = 0x20
DS_TILE = 0x2
DS_TRANSPARENTALPHA = 0x4
DS_TRANSPARENTCLR = 0x8

class Xform(XFORM):
    def __init__(self, m11: float = 0.0, m12: float = 0.0, 
                 m21: float = 0.0, m22: float = 0.0, 
                 dx: float = 0.0, dy: float = 0.0):
        super().__init__(m11, m12, m21, m22, dx, dy)
    
    @property
    def m11(self) -> float:
        return self.eM11
    
    @m11.setter
    def m11(self, m11: float):
        self.eM11 = m11
    
    @property
    def m12(self) -> float:
        return self.eM12
    
    @m12.setter
    def m12(self, m12: float):
        self.eM12 = m12
    
    @property
    def m21(self) -> float:
        return self.eM21
    
    @m21.setter
    def m21(self, m21: float):
        self.eM21 = m21
    
    @property
    def m22(self) -> float:
        return self.eM22
    
    @m22.setter
    def m22(self, m22: float):
        self.eM22 = m22
    
    @property
    def dx(self) -> float:
        return self.eDx
    
    @dx.setter
    def dx(self, dx: float):
        self.eDx = dx
    
    @property
    def dy(self) -> float:
        return self.eDy
    
    @dy.setter
    def dy(self, dy: float):
        self.eDy = dy

class DC(Handle):
    """
    Class, representing GDI Device Context (DC).
    """
    
    class Select:
        object: int | HANDLE
        dc: 'DC'
        
        def __init__(self, dc: 'DC', object: int | HANDLE):
            self.object = dc.select(object)
            self.dc = dc
            
        def __enter__(self):
            return self.object
        
        def __exit__(self, *_):
            self.dc.select(self.object)
    
    class PathPoint(Point):
        type: int
        
        def __init__(self, x: int = 0, y: int = 0, type: int = 0):
            super().__init__(x, y)
            self.type = type
    
    class Path:
        dc: 'DC'
        
        def __init__(self, dc: 'DC'):
            self.dc = dc
            
        def stroke(self):
            """
            Stroke the path.
            """
            
            if not StrokePath(self.dc):
                raise WinException()
        
        def stroke_and_fill(self):
            """
            Stroke and fill the path.
            """
            
            if not StrokeAndFillPath(self.dc):
                raise WinException()
            
        def fill(self):
            """
            Fill the path.
            """
            
            if not FillPath(self.dc):
                raise WinException()
            
        def begin(self):
            """
            Begin the path.
            """
            
            if not BeginPath(self.dc):
                raise WinException()
            
        def end(self):
            """
            End the path.
            """
            
            if not EndPath(self.dc):
                raise WinException()
            
        def __enter__(self):
            self.begin()
            return self
            
        def __exit__(self, *_):
            self.end()
            
        def abort(self):
            """
            Abort the path.
            """
            
            if not AbortPath(self.dc):
                raise WinException()
            
        def flatten(self):
            """
            Flatten the path.
            """
            
            if not FlattenPath(self.dc):
                raise WinException()
            
        def get(self) -> tuple['DC.PathPoint']:
            """
            Get the path points into tuple.
            """
            
            paths: IArray[DC.PathPoint]
            types: IArray[BYTE]
            nPaths: int
            
            nPaths = GetPath(self.dc, NULL, NULL, 0)
            if nPaths == -1:
                raise WinException()
            paths = (DC.PathPoint * nPaths)()
            types = (BYTE * nPaths)()
            nPaths = GetPath(self.dc, paths, types)
            if nPaths == -1:
                raise WinException()
            
            paths = list(paths)
            for i in range(nPaths):
                paths[i].type = types[i]
                
            return tuple(paths)
    
    class Pixels:
        class PixelsLine:
            dc: 'DC'
            x: int
            
            def __init__(self, dc: 'DC'):
                self.dc = dc
                self.x = 0
            
            def __getitem__(self, y: int) -> 'Color.BGR':
                return Color.BGR(GetPixel(self.dc, self.x, y))
            
            def __setitem__(self, y: int, color: int | Color.IConvertibleColor):
                self.dc.set_pixel(self.x, y, color)
        
        dc: 'DC'
        
        def __init__(self, dc: 'DC'):
            self.line = DC.Pixels.PixelsLine(dc)
            self.dc = dc
            
        def __getitem__(self, x: int) -> 'DC.Pixels.PixelsLine':
            self.line.x = x
            return self.line
    
    class Realize:
        dc: 'DC'
        palette: int | HANDLE | None
        
        def __init__(self, dc: 'DC', palette: int | HANDLE = NULL):
            self.dc = dc
            self.palette = palette
            
        def begin(self, palette: int | HANDLE=NULL):
            """
            Realize the palette.
            """
            if palette is not None:
                with self.dc.select_ex(palette):
                    RealizePalette(self.dc)
                
        def end(self, palette: int | HANDLE):
            """
            Unrealize the palette.
            """
            if palette is not None:
                UnrealizeObject(palette)
            
        def __enter__(self):
            self.begin(self.palette)
            return self
            
        def __exit__(self, exc_type, exc, tb):
            if self.palette is not None:
                self.end(self.palette)
    
    class ClipRegion:
        class Select:
            clip_region: 'DC.ClipRegion'
            region: int | HANDLE
            
            def __init__(self, clip_region: 'DC.ClipRegion', region: int | HANDLE):
                self.clip_region = clip_region
                self.region = region
                
            def __enter__(self):
                return self.clip_region.select(self.region)
            
            def __exit__(self, exc_type, exc, tb):
                self.clip_region.select(NULL)
                
        dc: 'DC'
        
        def __init__(self, dc: 'DC'):
            self.dc = dc
            
        def select(self, region: int | HANDLE, operation: int = RGN_COPY) -> int:
            """
            Select the clip region.
            """
            
            complexity = ExtSelectClipRgn(self.dc, region, operation)
            if complexity == ERROR: raise WinException()
            return complexity
        
        def select_ex(self, region: int | HANDLE) -> 'DC.ClipRegion.Select':
            """
            Select the clip region, extended version with RAII.
            """
            
            return DC.ClipRegion.Select(self, region)
        
        def offset(self, x: int, y: int) -> int:
            """
            Offset the clip region.
            """
            
            complexity = OffsetClipRgn(self.dc, x, y)
            if complexity == ERROR: raise WinException()
            return complexity
        
        def exclude(self, x: int, y: int, width: int, height: int) -> int:
            """
            Exclude the rectangle from clip region.
            """
            complexity = ExcludeClipRect(self.dc, x, y, x+width, y+height)
            if complexity == ERROR: raise WinException()
            return complexity
    
    class TransactSelect:
        n: Any
        f: Callable[[Any], Any]
        v: Any
        
        def __init__(self, n: Any, f: Callable[[Any], Any]):
            self.f = f
            self.n = n
            self.v = None
            
        def __enter__(self):
            self.v = self.f(self.n)
            return self
            
        def __exit__(self, *_):
            self.f(self.v)
    
    class Transact:
        dc: 'DC'
        index: int
        
        def __init__(self, dc: 'DC'):
            self.dc = dc
            self.index = 0
            
        def __enter__(self):
            self.index = self.dc.save()
            return self
            
        def __exit__(self, *_):
            self.dc.restore(self.index)
    
    class WorldTransform:
        dc: 'DC'
        
        def __init__(self, dc: 'DC'):
            self.dc = dc
        
        def get(self) -> Xform:
            """
            Get the world transform matrix.
            """
            xform = Xform()
            if not GetWorldTransform(self.dc, xform.ref()):
                raise WinException()
            return xform
        
        def set(self, xform: XFORM):
            """
            Set the world transform matrix.
            """
            if not SetWorldTransform(self.dc, xform.ref()):
                raise WinException()
            
        def modify(self, xform: XFORM | None = None, mode: int = MWT_IDENTITY):
            """
            Modify the world transform matrix.
            """
            if not ModifyWorldTransform(self.dc, xform.ref(), mode):
                raise WinException()
    
    _created: bool
    _hwnd: int | HWND | None
    
    pixels: Pixels
    path: Path
    realize: Realize
    clip_region: ClipRegion
    transform: WorldTransform
    
    def __init__(self, dc: int | None = NULL, hwnd: int | HWND | None = NULL):
        super().__init__(dc)
        self._created = False
        self._hwnd = hwnd
        self.path = self.Path(self)
        self.pixels = self.Pixels(self)
        self.realize = self.Realize(self)
        self.clip_region = self.ClipRegion(self)
        self.transform = self.WorldTransform(self)
    
    def close(self):
        if self._created:
            DeleteDC(self)
        else:
            ReleaseDC(self._hwnd, self)
        self._closed = True
            
    def create_compatible(self) -> 'DC':
        """
        Create compatible GDI device context from DC.
        """
        
        hDC = CreateCompatibleDC(self)
        if not hDC:
            raise WinException()
        dc = DC(hDC)
        dc._created = True
        return dc
    
    def create_compatible_bitmap(self, width: int, height: int) -> 'Bitmap':
        """
        Create compatible bitmap by provided width and height.
        """
        
        bitmap = Bitmap()
        bitmap.value = CreateCompatibleBitmap(self, width, height)
        if not bitmap.value:
            raise WinException()
        return bitmap
        
    @classmethod
    def get(cls, hwnd: int | HWND = NULL, region: int | HANDLE = NULL, flags: int = 0) -> 'DC':
        """
        Get the device context for HWND (for client area).
        """
        
        if region is None:
            hDC = GetDC(hwnd)
        else:
            hDC = GetDCEx(hwnd, region, flags)
        if not hDC:
            raise WinException()
        return DC(hDC, hwnd)
        
    @classmethod
    def window(self, window: int | HWND) -> 'DC':
        """
        Get the device context for HWND (for window area).
        """
        hDC = GetWindowDC(window)
        if not hDC:
            raise WinException()
        return DC(hDC, window)
        
    @property
    def clip_box(self) -> Rect:
        rc = Rect()
        if not GetClipBox(self, byref(rc)):
            raise WinException()
        return rc
        
    def select(self, hGdiObject: int | HANDLE) -> int:
        """
        Select the GDI object on DC.
        """
        
        return GDIObjectHandle.foreign_owner(SelectObject(self, hGdiObject))
    
    def select_ex(self, hGdiObject: int | HANDLE) -> 'DC.Select':
        """
        Select the GDI object on DC, extended version with RAII.
        """
        
        return DC.Select(self, hGdiObject)
    
    def text_out(self, x: int, y: int, text: str, options: int = 0,
                 rect: Rect | None = None, distances: list[int] | None = None):
        """
        Output the text to screen.
        """
        lpString = create_unicode_buffer(text)
        if rect is not None:
            lpRect = rect.ref()
        else:
            lpRect = NULL
        if distances is not None:
            lpDx = (INT*len(distances))(*distances)
        else:
            lpDx = NULL
        if not ExtTextOutW(self, x, y, options, lpRect, lpString, len(text), lpDx):
            raise WinException()
        
    def set_pixel(self, x: int, y: int, color: int | Color.IConvertibleColor) -> 'Color.BGR':
        """
        Set the pixel by given coordinates to given color.
        """
        
        crColor = SetPixel(self, x, y, _COLOR_TO_BGR(color))
        if crColor == CLR_INVALID:
            raise WinException()
        return Color.BGR(crColor)
    
    @property
    def text_color(self) -> 'Color.BGR':
        crColor = GetTextColor(self)
        if crColor == CLR_INVALID:
            raise WinException()
        return Color.BGR(crColor)
    
    @text_color.setter
    def text_color(self, text_color: int | Color.IConvertibleColor):
        self.set_text_color(text_color)
    
    def set_text_color(self, color: int | Color.IConvertibleColor) -> int:
        """
        Set the text color.
        """
        
        crColor = SetTextColor(self, _COLOR_TO_BGR(color))
        if crColor == CLR_INVALID:
            raise WinException()
        return crColor
    
    def set_text_color_ex(self, color: int | Color.IConvertibleColor) -> TransactSelect:
        """
        Set the text color (context manager).
        """
        return self.TransactSelect(color, self.set_text_color)
    
    @property
    def bk_color(self) -> 'Color.BGR':
        crColor = GetBkColor(self)
        if crColor == CLR_INVALID:
            raise WinException()
        return Color.BGR(crColor)
    
    @bk_color.setter
    def bk_color(self, bk_color: int | Color.IConvertibleColor):
        self.set_bk_color(bk_color)
    
    def set_bk_color(self, color: int | Color.IConvertibleColor) -> 'Color.BGR':
        """
        Set the background color.
        """
        
        crColor = SetBkColor(self, _COLOR_TO_BGR(color))
        if crColor == CLR_INVALID:
            raise WinException()
        return Color.BGR(crColor)
    
    def set_bk_color_ex(self, color: int | Color.IConvertibleColor) -> TransactSelect:
        """
        Set the background color (context manager).
        """
        return self.TransactSelect(color, self.set_bk_color)
    
    @property
    def bk_mode(self) -> int:
        mode = GetBkMode(self)
        if mode == 0:
            raise WinException()
        return mode
    
    @bk_mode.setter
    def bk_mode(self, bk_mode: int):
        self.set_bk_mode(bk_mode)
    
    def set_bk_mode(self, mode: int) -> int:
        """
        Set the background mode.
        """
        
        dwPrevMode = SetBkMode(self, mode)
        if dwPrevMode == 0:
            raise WinException()
        return dwPrevMode
    
    def set_bk_mode_ex(self, mode: int) -> TransactSelect:
        """
        Set the background mode (context manager).
        """
        return self.TransactSelect(mode, self.set_bk_mode)
    
    @property
    def text_align(self) -> int:
        dwAlign = GetTextAlign(self)
        if dwAlign == GDI_ERROR:
            raise WinException()
        return dwAlign
    
    @text_align.setter
    def text_align(self, text_align: int):
        self.set_text_align(text_align)
    
    def set_text_align(self, text_align: int) -> int:
        """
        Set the text align.
        """
        
        dwPrevAlign = SetTextAlign(self, text_align)
        if dwPrevAlign == GDI_ERROR:
            raise WinException()
        return dwPrevAlign
    
    def set_text_align_ex(self, text_align: int) -> TransactSelect:
        """
        Set the text align (context manager).
        """
        return self.TransactSelect(text_align, self.set_text_align)
    
    def bit_blt(self, dstX: int, dstY: int, srcX: int, srcY: int, 
                width: int, height: int, srcHdc: int | HDC, rop: int):
        """
        GDI Device context BitBlt.
        """
        
        if not BitBlt(self, dstX, dstY, width, height, srcHdc, srcX, srcY, rop):
            raise WinException()
    
    def stretch_blt(self, dstX: int, dstY: int, srcX: int, srcY: int, 
                dstWidth: int, dstHeight: int, srcWidth: int, srcHeight: int, 
                srcHdc: int | HDC, rop: int):
        """
        GDI Device context StretchBlt.
        """
        
        if not StretchBlt(self, dstX, dstY, dstWidth, dstHeight,
                      srcHdc, srcX, srcY, srcWidth, srcHeight, rop):
            raise WinException()
    
    def pat_blt(self, x: int, y: int, width: int, height: int, rop: int):
        """
        GDI Device context PatBlt.
        """
        
        if not PatBlt(self, x, y, width, height, rop):
            raise WinException()
        
    def transparent_blt(self, srcX: int, srcY: int, dstX: int, dstY: int, 
                        srcHdc: int | HANDLE, srcWidth: int, srcHeight: int,
                        dstWidth: int, dstHeight: int, transparent: int):
        """
        GDI Device context TransparentBlt.
        """
        
        if not TransparentBlt(self, srcX, srcY, dstWidth, dstHeight, 
                              srcHdc, dstX, dstY, srcWidth, srcHeight, transparent):
            raise WinException()
    
    def ellipse(self, rcEllps: RECT):
        """
        Draw an ellipse.
        """
        
        if not Ellipse(self, rcEllps.left, rcEllps.top, rcEllps.right, rcEllps.bottom):
            raise WinException()
        
    def fill(self, rect: RECT, hbr: int | HANDLE):
        """
        Fill the given rect with brush.
        """
        
        if not FillRect(self, byref(rect), hbr):
            raise WinException()
        
    def invert_rect(self, rect: RECT):
        """
        Invert the given rect
        """
        
        if not InvertRect(self, byref(rect)):
            raise WinException()
        
    def get_text_extent_point(self, text: str) -> Size:
        """
        Get text extent point by text.
        """
        
        sizeText = Size()
        buf = create_unicode_buffer(text)
        GetTextExtentPointW(self, buf, len(text), byref(sizeText))
        return sizeText
    
    def draw_icon(self, x: int, y: int, width: int, height: int,
                  icon: int | HANDLE, step: int = 0, 
                  flicker_free_draw: int | HANDLE = NULL,
                  flags: int = DI_NORMAL):
        """
        Draw the icon on device context.
        """
        
        if not DrawIconEx(self, x, y, icon, width, height, step, flicker_free_draw, flags):
            raise WinException()
        
    def draw_state(self, x: int, y: int, flags: int, fore_brush: int | HANDLE = NULL, callback: Callable = None,
                   width: int = 0, height: int = 0, lData: int = NULL, wData: int = NULL):
        """
        GDI device context DrawState.
        """
        
        if callback is not None:
            callback = DRAWSTATEPROC(callback)
        if not DrawStateW(self, fore_brush, i_cast(callback, DRAWSTATEPROC),
                          PtrUtil.get_address(lData), 
                          PtrUtil.get_address(wData),
                          x, y, width, height, flags):
            raise WinException()
        
    def move(self, x: int, y: int) -> POINT:
        """
        Move the pointer to (x, y) and return previous position.
        """
        
        pt = POINT()
        if not MoveToEx(self, x, y, byref(pt)):
            raise WinException()
        return pt
    
    def line(self, x: int, y: int):
        """
        Line to (x, y).
        """
        
        if not LineTo(self, x, y):
            raise WinException()
        
    def line_2(self, x1: int, y1: int, x2: int, y2: int):
        """
        Line from (x1, y1) to (x2, y2).
        """
        pt = POINT()
        if not MoveToEx(self, x1, y1, byref(pt)):
            raise WinException()
        if not LineTo(self, x2, y2):
            raise WinException()
        if not MoveToEx(self, pt.x, pt.y, NULL):
            raise WinException()
    
    @property
    def rop2(self) -> int:
        rop2 = GetROP2(self)
        if not rop2:
            raise WinException()
        return rop2
    
    @rop2.setter
    def rop2(self, rop2: int):
        self.set_rop2(rop2)
        
    def set_rop2(self, rop2: int) -> int:
        """
        Set the ROP2.
        """
        
        iPrevROP2 = SetROP2(self, rop2)
        if not iPrevROP2:
            raise WinException()
        return iPrevROP2
        
    @property
    def poly_fill_mode(self) -> int:
        iMode = GetPolyFillMode(self)
        if not iMode:
            raise WinException()
        return iMode
    
    @poly_fill_mode.setter
    def poly_fill_mode(self, poly_fill_mode: int):
        self.set_poly_fill_mode(poly_fill_mode)
        
    def set_poly_fill_mode(self, poly_fill_mode: int) -> int:
        """
        Set the polygon fill mode.
        """
        
        dwPrevPolyFillMode = SetPolyFillMode(self, poly_fill_mode)
        if not dwPrevPolyFillMode:
            raise WinException()
        return dwPrevPolyFillMode
        
    def gradient(self, vertices: Iterable[TRIVERTEX],
                 meshes: Iterable[GRADIENT_TRIANGLE | GRADIENT_RECT],
                 mode: int):
        """
        Draw the gradient triangle/rectangle.
        """
        
        nVertex = len(vertices)
        pVertices = (TRIVERTEX * nVertex)(*vertices)
        nMesh = len(meshes)
        pMeshes = (type(meshes[0]) * nMesh)(*meshes)
        if not GradientFill(self, pVertices, nVertex, pMeshes, nMesh, mode):
            raise WinException()
        
    def polygon(self, vertices: 'GraphicUtils.PointArray'):
        """
        Draw the polygon.
        """
        
        pVertices = GraphicUtils.point_array(vertices)
        if not Polygon(self, pVertices, len(vertices)):
            raise WinException()
        
    def frame(self, rc: RECT, brush: int | HANDLE):
        """
        Frame the given rect.
        """
        
        if not FrameRect(self, byref(rc), brush):
            raise WinException()
        
    def frame_region(self, region: int | HANDLE, brush: int | HANDLE,
                     width: int, height: int):
        """
        Frame the given region.
        """
        
        if not FrameRgn(self, region, brush, width, height):
            raise WinException()
        
    @property
    def bounds(self) -> Rect:
        bounds = Rect()
        if not GetBoundsRect(self, byref(bounds), 0):
            raise WinException()
        return bounds
    
    @bounds.setter
    def bounds(self, bounds: RECT):
        if not SetBoundsRect(self, byref(bounds), 0):
            raise WinException()
        
    def select_palette(self, palette: int | HANDLE, force_background: bool = False):
        """
        Select the given palette.
        """
        hPalettePrev = SelectPalette(self, palette, force_background)
        return Palette.foreign_owner(hPalettePrev)
    
    def draw_3d_rect(self, x: int, y: int, width: int, height: int,
                     top_left: int | Color.IConvertibleColor,
                     bottom_right: int | Color.IConvertibleColor):
        """
        Draw 3D rect on device context. Direct CDC::Draw3dRect reimplementation.
        """
        
        top_left, bottom_right = _COLOR_TO_BGR(top_left), _COLOR_TO_BGR(bottom_right)
        
        with Brush.create(top_left) as top_left_brush, Brush.create(bottom_right) as bottom_right_brush:
            self.fill(Rect.create(x, y, width - 1, 1), top_left_brush)
            self.fill(Rect.create(x, y, 1, height - 1), top_left_brush)
            
            self.fill(Rect.create(x + width, y, -1, height), bottom_right_brush)
            self.fill(Rect.create(x, y + height, width, -1), bottom_right_brush)
    
    @property
    def viewport_origin(self) -> tuple[int, int]:
        pt = POINT()
        if not GetViewportOrgEx(self, byref(pt)):
            raise WinException()
        return (pt.x, pt.y)
    
    @viewport_origin.setter
    def viewport_origin(self, viewport_origin: 'GraphicUtils.Point'):
        x, y = GraphicUtils.point_tuple(viewport_origin)
        if not SetViewportOrgEx(self, x, y, NULL):
            raise WinException()
        
    @property
    def viewport_extents(self) -> tuple[int, int]:
        extents = SIZE()
        if not GetViewportExtEx(self, byref(extents)):
            raise WinException()
        return (extents.cx, extents.cy)
    
    @viewport_extents.setter
    def viewport_extents(self, viewport_extents: 'GraphicUtils.Size'):
        x, y = GraphicUtils.size_tuple(viewport_extents)
        if not SetViewportExtEx(self, x, y, NULL):
            raise WinException()
    
    @property
    def window_origin(self) -> tuple[int, int]:
        pt = POINT()
        if not GetWindowOrgEx(self, byref(pt)):
            raise WinException()
        return (pt.x, pt.y)
    
    @window_origin.setter
    def window_origin(self, window_origin: 'GraphicUtils.Point'):
        x, y = GraphicUtils.point_tuple(window_origin)
        if not SetWindowOrgEx(self, x, y, NULL):
            raise WinException()
        
    @property
    def window_extents(self) -> tuple[int, int]:
        extents = SIZE()
        if not GetWindowExtEx(self, byref(extents)):
            raise WinException()
        return (extents.cx, extents.cy)
    
    @window_extents.setter
    def window_extents(self, window_extents: 'GraphicUtils.Size'):
        x, y = GraphicUtils.size_tuple(window_extents)
        if not SetWindowExtEx(self, x, y, NULL):
            raise WinException()
        
    def offset_viewport_origin(self, *args) -> tuple[int, int]:
        """
        Offset the viewport origin.
        """
        
        if len(args) == 1:
            x, y = GraphicUtils.point_tuple(args[0])
        else:
            x, y = GraphicUtils.point_tuple(args)
        pt = POINT()
        if not OffsetViewportOrgEx(self, x, y, byref(pt)):
            raise WinException()
        return (pt.x, pt.y)
        
    def offset_window_origin(self, *args) -> tuple[int, int]:
        """
        Offset the window origin.
        """
        
        if len(args) == 1:
            x, y = GraphicUtils.point_tuple(args[0])
        else:
            x, y = GraphicUtils.point_tuple(args)
        pt = POINT()
        if not OffsetWindowOrgEx(self, x, y, byref(pt)):
            raise WinException()
        return (pt.x, pt.y)
    
    def stretch_di_bits(
        self, x0: int, y0: int, x1: int, y1: int, 
        w0: int, h0: int, w1: int, h1: int,
        bits: bytes | int, bmi: BITMAPINFO, 
        rop: int = SRCCOPY, usage: int = DIB_RGB_COLORS):
        """
        Stretch DIB bits from buffer to window.
        """
        if not StretchDIBits(self, x0, y0, w0, h0, x1, y1, w1, h1, bits, bmi.ref(), usage, rop):
            raise WinException()
        
    def get_di_bits(self, bm: int | HANDLE, bits: WT_ADDRLIKE, info: BITMAPINFO, 
                    start: int = 0, lines: int = 0, usage: int = DIB_RGB_COLORS):
        """
        Get DIB bits from bitmap.
        """
        if not GetDIBits(self, bm, start, lines, bits, info.ref(), usage):
            raise WinException()
        
    def draw_edge(self, rect: RECT, edge: int, flags: int):
        """
        Draw 1 edge or 1+ edges of rectangle.
        """
        if not DrawEdge(self, rect.ref(), edge, flags):
            raise WinException()
        
    def draw_focus_rect(self, rect: RECT):
        """
        Draw rectangle in focused style.
        """
        if not DrawFocusRect(self, rect.ref()):
            raise WinException()
        
    def draw_frame_control(self, rect: RECT, type: int, state: int):
        """
        Draw frame control of the specified type and style.
        """
        if not DrawFrameControl(self, rect.ref(), type, state):
            raise WinException()
        
    def draw_border_3d(self, rect: RECT, style: int, sides: int):
        """
        Draw the 3D border.
        """
        self.draw_edge(rect, style & 0xf, sides | (style & 0xf))
    
    def draw_line_3d(self, rect: RECT, style: int):
        """
        Draw the 3D border.
        """
        self.draw_edge(rect, style & 0xf, BF_LEFT | (style & 0xf))
    
    def capabilities(self, index: int) -> int:
        """
        Get the device context capabilities.
        """
        return GetDeviceCaps(self, index)
    
    def draw_text(self, text: str, rect: RECT, fmt: int):
        """
        Draw the text.
        """
        if not DrawTextW(self, text, len(text), rect.ref(), fmt):
            raise WinException()
        
    def rectangle(self, rc: RECT):
        """
        Draw the rectangle.
        """
        if not Rectangle(self, *tuple(rc)):
            raise WinException()
        
    def draw_stream(self, lp: MemoryIO | WT_ADDRLIKE, size: int | None = None):
        """
        Draw the by internal GDI stream operation like nine-grid stretching.
        """
        if isinstance(lp, MemoryIO):
            size = lp.memory_size - lp.memory_position
            lp = lp.memory_address + lp.memory_position
        if not GdiDrawStream(self, size, lp):
            raise WinException()
    
    def ninegrid_stretch(self, bitmap: int | HANDLE, rect: RECT, margins: MARGINS, clip: RECT | None = None, source: RECT | None = None, options: int = 0, transparent_color: int | Color.IConvertibleColor = 0):
        """
        Perform the Nine-Grid stretch of the bitmap.
        """
        if clip is None:
            clip = rect
        if source is None:
            bmp = bitmap
            if not isinstance(bmp, Bitmap):
                bmp = Bitmap.foreign_owner(bmp)
            bmp_desc = bmp.object
            source = Rect.create(0, 0, bmp_desc.bmWidth, bmp_desc.bmHeight)
        with io.BytesIO() as stream_io:
            stream = ToolStreamOverIO(stream_io)
            # 0x44727753 'DrwS' / 'SwrD'
            stream.write(b'SwrD')
            # op 0
            stream.write_uint32(0)
            stream.write_uint32(self.value)
            stream.write_structure(rect)
            # op 1
            stream.write_uint32(1)
            stream.write_uint32(bitmap.value)
            # op 9
            stream.write_uint32(9)
            stream.write_structure(clip)
            stream.write_structure(source)
            stream.write_uint32(options)
            stream.write_structure(margins)
            stream.write_uint32(transparent_color)
            # save written data
            stream.seek(0)
            data = stream.read()
        with MemoryIO.allocate(len(data)) as memory:
            # write data to memory
            memory.write(data)
            memory.seek(0)
            # GdiDrawStream
            self.draw_stream(memory)
        
    def caps(self, index: int) -> int:
        """
        Get the device context capabilities.
        """
        return self.capabilities(index)
    
    def save(self) -> int:
        """
        Save the DC state into context stack.
        """
        index = SaveDC(self)
        if not index: raise WinException()
        return index
    
    def restore(self, index: int):
        """
        Restore the specified DC state.
        """
        if not RestoreDC(self, index):
            raise WinException()
        
    def transact(self) -> Transact:
        """
        Start the save-restore DC transaction.
        """
        return self.Transact(self)
    
    def metrics(self) -> 'TextMetric':
        """
        Get the text metrics of current selected font.
        """
        metrics = TextMetric()
        if not GetTextMetricsW(self, metrics.ref()):
            raise WinException()
        return metrics
    
    @property
    def layout(self) -> int:
        layout = GetLayout(self)
        if layout == 0:
            raise WinException()
        return layout
    
    @layout.setter
    def layout(self, layout: int):
        self.set_layout(layout)
    
    def set_layout(self, layout: int) -> int:
        """
        Set the DC layout.
        """
        
        SetLastError(0)
        dwPrevLayout = SetLayout(self, layout)
        if dwPrevLayout == 0:
            code = GetLastError()
            if code != 0:
                raise WinException(code)
        return dwPrevLayout
    
    def lp_to_dp(self, points: Iterable[GraphicUtils.Point]) -> tuple[Point, ...]:
        """
        Map the given Logical points of DC to the Device points.
        """
        pointsToMap = [GraphicUtils.point(point) for point in points]
        length = len(points)
        pPoints = (Point * length)(*pointsToMap)
        LPtoDP(self, pPoints, length)
        return tuple(pPoints)
    
    def dp_to_lp(self, points: Iterable[GraphicUtils.Point]) -> tuple[Point, ...]:
        """
        Map the given Device points of DC to the Logical points.
        """
        pointsToMap = [GraphicUtils.point(point) for point in points]
        length = len(points)
        pPoints = (Point * length)(*pointsToMap)
        DPtoLP(self, pPoints, length)
        return tuple(pPoints)
    
    @property
    def width(self) -> int:
        return self.caps(HORZRES)
    
    @property
    def height(self) -> int:
        return self.caps(VERTRES)
    
    @property
    def size(self) -> int:
        return self.width, self.height
    
    def round_rect(self, rect: RECT, width: int, height: int):
        """
        Draw rect with rounded corners.
        """
        if not RoundRect(self, rect.left, rect.top, rect.right, rect.bottom, width, height):
            raise WinException()
        
    @property
    def graphics_mode(self) -> int:
        mode = GetGraphicsMode(self)
        if not mode: raise WinException()
        return mode
    
    @graphics_mode.setter
    def graphics_mode(self, graphics_mode: int):
        self.set_graphics_mode(graphics_mode)
    
    def set_graphics_mode(self, graphics_mode: int) -> int:
        """
        Set graphics mode.
        """
        previous = SetGraphicsMode(self, graphics_mode)
        if not previous: raise WinException()
        return previous
    
    def set_graphics_mode_ex(self, graphics_mode: int) -> TransactSelect:
        """
        Set graphics mode (context manager).
        """
        return self.TransactSelect(graphics_mode, self.set_graphics_mode)

    def arc(self, rect: Rect, x1: int, y1: int, x2: int, y2: int):
        """
        Draw arc (from {x1,y1} to {x2,y2}) limited in bounds rect.
        """
        if not Arc(self, rect.left, rect.top, rect.right, rect.bottom, x1, y1, x2, y2):
            raise WinException()
        
    def angle_arc(self, x: int, y: int, r: int, start: float, sweep: float):
        """
        Draw angle arc using {x, y} coordinates, radius and start/sweep angles.
        """
        if not AngleArc(self, x, y, r, start, sweep):
            raise WinException()

    def arc_to(self, rect: Rect, x1: int, y1: int, x2: int, y2: int):
        """
        Draw arc (from {x1,y1} to {x2,y2}) limited in bounds rect (and move the internal DC position).
        """
        if not ArcTo(self, rect.left, rect.top, rect.right, rect.bottom, x1, y1, x2, y2):
            raise WinException()
        
    def flood_fill(self, x: int, y: int, color: int | Color.IConvertibleColor, type: int = FLOODFILLBORDER):
        """
        Execute the flood fill operation.
        """
        if not ExtFloodFill(self, x, y, _COLOR_TO_BGR(color), type):
            raise WinException()
        
    def pie(self, rect: Rect, x1: int, y1: int, x2: int, y2: int):
        """
        Draw pie (from {x1,y1} to {x2,y2}) limited in bounds rect.
        """
        if not Pie(self, rect.left, rect.top, rect.right, rect.bottom, x1, y1, x2, y2):
            raise WinException()
        
    def poly_polygon(self, polygons: Iterable[GraphicUtils.PointArray]):
        """
        Draw poly-polygons over DC.
        """
        lengths = (INT*len(polygons))(*[len(polygon) for polygon in polygons])
        polygons = GraphicUtils.point_array([n for x in polygons for n in x])
        if not PolyPolygon(self, polygons, lengths, len(lengths)):
            raise WinException()
        
    def polyline(self, vertices: 'GraphicUtils.PointArray'):
        """
        Draw the polyline.
        """
        pVertices = GraphicUtils.point_array(vertices)
        if not Polyline(self, pVertices, len(vertices)):
            raise WinException()
        
    def poly_polyline(self, polylines: Iterable[GraphicUtils.PointArray]):
        """
        Draw poly-polylines over DC.
        """
        lengths = (INT*len(polylines))(*[len(polylines) for polyline in polylines])
        polylines = GraphicUtils.point_array([n for x in polylines for n in x])
        if not PolyPolyline(self, polylines, lengths, len(lengths)):
            raise WinException()
        
    def bezier(self, vertices: GraphicUtils.PointArray):
        """
        Draw one or more bezier curves.
        """
        pVertices = GraphicUtils.point_array(vertices)
        if not PolyBezier(self, pVertices, len(vertices)):
            raise WinException()
        
    def bezier_to(self, vertices: GraphicUtils.PointArray):
        """
        Draw one or more bezier curves (and move the internal DC position).
        """
        pVertices = GraphicUtils.point_array(vertices)
        if not PolyBezierTo(self, pVertices, len(vertices)):
            raise WinException()
        
    def poly_draw(self, vertices: Iterable[PathPoint]):
        """
        Draw multiple bezier curves or line segments.
        """
        pVertices = (POINT*len(vertices))(*vertices)
        pTypes = (INT*len(types))(*[vertex.type for vertex in vertices])
        if not PolyDraw(self, pVertices, pTypes, len(vertices)):
            raise WinException()
        
    @property
    def arc_direction(self) -> int:
        direction = GetArcDirection(self)
        if not direction: raise WinException()
        return direction
    
    @arc_direction.setter
    def arc_direction(self, arc_direction: int):
        self.set_arc_direction(arc_direction)
        
    def set_arc_direction(self, arc_direction: int) -> int:
        """
        Set arc direction (clockwise or counter-clockwise).
        """
        previous = SetArcDirection(self, arc_direction)
        if not previous: raise WinException()
        return previous
    
    def set_arc_direction_ex(self, arc_direction: int) -> TransactSelect:
        """
        Set arc direction (clockwise or counter-clockwise) (context manager).
        """
        return self.TransactSelect(arc_direction, self.set_arc_direction)

    @property
    def stretch_blt_mode(self) -> int:
        mode = GetStretchBltMode(self)
        if not mode: raise WinException()
        return mode
    
    @stretch_blt_mode.setter
    def stretch_blt_mode(self, stretch_blt_mode: int):
        self.set_stretch_blt_mode(stretch_blt_mode)
    
    def set_stretch_blt_mode(self, stretch_blt_mode: int) -> int:
        """"
        Set StretchBlt mode.
        """
        previous = SetStretchBltMode(self, stretch_blt_mode)
        if not previous: raise WinException()
        return previous
    
    def set_stretch_blt_mode_ex(self, stretch_blt_mode: int) -> TransactSelect:
        """
        Set StretchBlt mode (context manager).
        """
        return self.TransactSelect(stretch_blt_mode, self.set_stretch_blt_mode)

    def alpha_blend(self, dest: RECT, source: RECT, source_dc: int | HANDLE, 
                    blend_function: BLENDFUNCTION = BLENDFUNCTION(AC_SRC_OVER, 0, 255, AC_SRC_ALPHA)):
        """
        Blit the source rect from source DC to destination rect of destination DC with alpha-blending.
        """
        if not AlphaBlend(self, 
                          dest.x, dest.y, dest.width, dest.height,
                          source_dc, 
                          source.x, source.y, source.width, source.height, 
                          blend_function):
            raise WinException()
        
    def set_di_bits(self, bitmap: int | HANDLE, bits: WT_ADDRLIKE | MemoryIO, info: BITMAPINFO, lines: int | None = None, start: int = 0, use: int = DIB_RGB_COLORS):
        """
        Set DIB bits in bitmap.
        """
        if lines is None:
            lines = bitmap.object.height
        if isinstance(bits, MemoryIO):
            bits = bits.memory_address + bits.memory_position
        if not SetDIBits(self, bitmap, start, lines, bits, info.ref(), use):
            raise WinException()
        
    def draw_bitmap(self, bitmap: int | HANDLE, rect: RECT, alpha: bool = False):
        """
        Draw bitmap on DC.
        """
        with self.create_compatible() as memory_dc:
            memory_dc.select(bitmap)
            if not alpha:
                self.bit_blt(rect.left, rect.top, 0, 0, rect.right - rect.left, rect.bottom - rect.top, memory_dc, SRCCOPY)
            else:
                self.alpha_blend(rect, Rect.create(0, 0, rect.right - rect.left, rect.bottom - rect.top), memory_dc)

    @property
    def map_mode(self) -> int:
        map_mode = GetMapMode(self)
        if not map_mode: raise WinException()
        return map_mode
    
    @map_mode.setter
    def map_mode(self, map_mode: int):
        self.set_map_mode(map_mode)
    
    def set_map_mode(self, map_mode: int) -> int:
        """
        Set the mapping mode.
        """
        previous = SetMapMode(self, map_mode)
        if not previous: raise WinException()
        return previous
    
    def set_map_mode_ex(self, map_mode: int) -> TransactSelect:
        """
        Set the mapping mode (context manager).
        """
        return self.TransactSelect(map_mode, self.set_map_mode)
    
    def fill_ex(self, rect: Rect, color: int | Color.IConvertibleColor):
        """
        Fill rectangle (optimized version: with ExtTextOutW).
        """
        with self.set_bk_color_ex(_COLOR_TO_BGR(color)):
            self.text_out(0, 0, '', ETO_OPAQUE, rect)
    
    def frame_ex(self, rect: Rect, frame_width: int, color: int | Color.IConvertibleColor):
        """
        Frame rectangle with solid color (optimized version: with ExtTextOutW).
        """
        non_frame = rect.copy()
        non_frame.left += frame_width
        non_frame.top += frame_width
        non_frame.right -= frame_width
        non_frame.bottom -= frame_width
        with self.create_compatible() as mem_dc:
            with self.create_compatible_bitmap(non_frame.width, non_frame.height):
                mem_dc.bit_blt(0, 0, rect.left, rect.top, rect.width, rect.height, self, SRCCOPY)
                with self.set_bk_color_ex(_COLOR_TO_BGR(color)):
                    self.text_out(0, 0, '', ETO_OPAQUE, rect)
                self.bit_blt(rect.top, rect.left, 0, 0, rect.width, rect.height, mem_dc, SRCCOPY)
                
    @property
    def brush(self) -> TUnion['Brush', None]:
        return Brush.foreign_owner(GetCurrentObject(self, OBJ_BRUSH))
    
    def set_brush(self, brush: int | HANDLE) -> TUnion['Brush', None]:
        """
        Set current brush.
        """
        return Brush.foreign_owner(SelectObject(self, brush))
    
    @brush.setter
    def brush(self, brush: int | HANDLE):
        self.set_brush(brush)
    
    def set_brush_ex(self, brush: int | HANDLE) -> TransactSelect:
        """
        Set current brush (context manager).
        """
        return self.TransactSelect(brush, self.set_brush)
                
    @property
    def pen(self) -> TUnion['Pen', None]:
        return Pen.foreign_owner(GetCurrentObject(self, OBJ_PEN))
    
    def set_pen(self, pen: int | HANDLE) -> TUnion['Pen', None]:
        """
        Set current pen.
        """
        return Pen.foreign_owner(SelectObject(self, pen))
    
    @pen.setter
    def pen(self, pen: int | HANDLE):
        self.set_pen(pen)
    
    def set_pen_ex(self, pen: int | HANDLE) -> TransactSelect:
        """
        Set current pen (context manager).
        """
        return self.TransactSelect(pen, self.set_pen)
                
    @property
    def font(self) -> TUnion['Font', None]:
        return Font.foreign_owner(GetCurrentObject(self, OBJ_FONT))
    
    def set_font(self, font: int | HANDLE) -> TUnion['Font', None]:
        """
        Set current font.
        """
        return Font.foreign_owner(SelectObject(self, font))
    
    @font.setter
    def font(self, font: int | HANDLE):
        self.set_font(font)
    
    def set_font_ex(self, font: int | HANDLE) -> TransactSelect:
        """
        Set current font (context manager).
        """
        return self.TransactSelect(font, self.set_font)
    
    @property
    def bitmap(self) -> TUnion['Bitmap', None]:
        return Bitmap.foreign_owner(GetCurrentObject(self, OBJ_BITMAP))
    
    def set_bitmap(self, bitmap: int | HANDLE) -> TUnion['Bitmap', None]:
        """
        Set current bitmap.
        """
        return Bitmap.foreign_owner(SelectObject(self, bitmap))
    
    @bitmap.setter
    def bitmap(self, bitmap: int | HANDLE):
        self.set_bitmap(bitmap)
    
    def set_bitmap_ex(self, bitmap: int | HANDLE) -> TransactSelect:
        """
        Set current bitmap (context manager).
        """
        return self.TransactSelect(bitmap, self.set_bitmap)

class Monitor(HMONITOR):
    @classmethod
    def from_window(cls, window: int | HWND, flags: int = MONITOR_DEFAULTTONULL) -> TUnion['Monitor', None]:
        hm = MonitorFromWindow(window, flags)
        if not hm: return None
        return Monitor(hm)
    
    @classmethod
    def from_rect(cls, rc: RECT, flags: int = MONITOR_DEFAULTTONULL) -> TUnion['Monitor', None]:
        hm = MonitorFromRect(rc.ref(), flags)
        if not hm: return None
        return Monitor(hm)
    
    @classmethod
    def from_point(cls, x: int, y: int, flags: int = MONITOR_DEFAULTTONULL) -> TUnion['Monitor', None]:
        hm = MonitorFromPoint(Point(x, y), flags)
        if not hm: return None
        return Monitor(hm)
    
    def information(self) -> MONITORINFOEXW:
        miex = MONITORINFOEXW()
        miex.cbSize = miex.size()
        if not GetMonitorInfoW(self, miex.ref()):
            raise WinException()
        return miex
    
    @property
    def width(self) -> int:
        return i_cast_structure(self.information().rcMonitor, Rect).width
    
    @property
    def height(self) -> int:
        return i_cast_structure(self.information().rcMonitor, Rect).height

class DPIUtil:
    system_dpi = float(DC.get().capabilities(LOGPIXELSX))
    scale_factor = system_dpi / 96.0
    
    @staticmethod
    def adjust(lx: int, ly: int) -> tuple[int, int]:
        return DPIUtil.adjust_single(lx), DPIUtil.adjust_single(ly)
    
    @staticmethod
    def adjust_single(li: int) -> int:
        return round(DPIUtil.scale_factor * li)
    
    @staticmethod
    def window(window: int | HANDLE) -> tuple[float, float]:
        if not is_null(GetDpiForMonitor):
            hmonitor = MonitorFromWindow(window, MONITOR_DEFAULTTONULL)
            if not hmonitor:
                return DPIUtil.system_dpi
            
            dpi_x = UINT()
            dpi_y = UINT()
            hr = GetDpiForMonitor(hmonitor, MDT_EFFECTIVE_DPI, byref(dpi_x), byref(dpi_y))
            if FAILED(hr):
                return DPIUtil.system_dpi
            
            return float(dpi_x.value), float(dpi_y.value)
        return DPIUtil.system_dpi

MONITOR_DPI_TYPE = INT
MDT_EFFECTIVE_DPI = 0
MDT_ANGULAR_DPI = 1
MDT_RAW_DPI = 2

shcore = get_win_library('shcore.dll')

@shcore.foreign(HRESULT, HMONITOR, MONITOR_DPI_TYPE, PUINT, PUINT)
def GetDpiForMonitor(hmonitor: int, dpiType: int, dpiX: IPointer[UINT], dpiY: IPointer[UINT]) -> int: ...

class BitmapInfo(BITMAPINFO):
    def __init__(self, width: int, height: int, bpp: int, **kwargs):
        super().__init__(**kwargs)
        self.bmiHeader.biSize = BITMAPINFOHEADER.size()
        if bpp == -1: return
        self.bmiHeader.biWidth = width
        self.bmiHeader.biHeight = -height
        self.bmiHeader.biPlanes = 1
        self.bmiHeader.biBitCount = bpp
    
    @property
    def width(self) -> int:
        return self.bmiHeader.biWidth
    
    @width.setter
    def width(self, width: int):
        self.bmiHeader.biWidth = width
        
    @property
    def height(self) -> int:
        return self.bmiHeader.biHeight
    
    @height.setter
    def height(self, height: int):
        self.bmiHeader.biHeight = height
        
    @property
    def image_size(self) -> int:
        return self.bmiHeader.biSizeImage
    
    @image_size.setter
    def image_size(self, image_size: int):
        self.bmiHeader.biSizeImage = image_size
        
    @property
    def bpp(self) -> int:
        return self.bmiHeader.biBitCount
    
    @bpp.setter
    def bpp(self, bpp: int):
        self.bmiHeader.biBitCount = bpp

class Pen(GDIObjectHandle):
    """
    Class, representing GDI Pen object.
    """
    object: LOGPEN
    
    @classmethod
    def create(cls, style: int, width: int, color: int | Color.IConvertibleColor) -> 'Pen':
        """
        Create the pen.
        """
        
        pen = cls()
        pen.value = CreatePen(style, width, _COLOR_TO_BGR(color))
        if not pen.value:
            raise WinException()
        return pen
    
    @property
    def color(self) -> Color.BGR:
        color = GetDCPenColor(self)
        if color == CLR_INVALID:
            raise WinException()
        return Color.BGR(color)
    
    def set_color(self, color: int | Color.IConvertibleColor) -> Color.BGR:
        """
        Set pen color.
        """
        previous = SetDCPenColor(self, _COLOR_TO_BGR(color))
        if previous == CLR_INVALID:
            raise WinException()
        return Color.BGR(previous)
    
    def set_color_ex(self, color: int | Color.IConvertibleColor) -> DC.TransactSelect:
        """
        Set pen color (context manager).
        """
        return DC.TransactSelect(color, self.set_color)
    
    @color.setter
    def color(self, color: int | Color.IConvertibleColor):
        self.set_color(color)

class Brush(GDIObjectHandle):
    """
    Class, representing GDI Brush object.
    """
    object: LOGBRUSH
    
    @classmethod
    def create(cls, color: int | Color.IConvertibleColor, hatch: int | None = None) -> 'Brush':
        """
        Create the brush.
        """
        brush = Brush()
        if hatch is None:
            brush.value = CreateSolidBrush(_COLOR_TO_BGR(color))
        else:
            brush.value = CreateHatchBrush(hatch, _COLOR_TO_BGR(color))
        if not brush.value:
            raise WinException()
        return brush
    
    @property
    def color(self) -> Color.BGR:
        color = GetDCBrushColor(self)
        if color == CLR_INVALID:
            raise WinException()
        return Color.BGR(color)
    
    def set_color(self, color: int | Color.IConvertibleColor) -> Color.BGR:
        """
        Set brush color.
        """
        previous = SetDCBrushColor(self, _COLOR_TO_BGR(color))
        if previous == CLR_INVALID:
            raise WinException()
        return Color.BGR(previous)
    
    def set_color_ex(self, color: int | Color.IConvertibleColor) -> DC.TransactSelect:
        """
        Set brush color (context manager).
        """
        return DC.TransactSelect(color, self.set_color)
    
    @color.setter
    def color(self, color: int | Color.IConvertibleColor):
        self.set_color(color)
        
class PatternBrush(GDIObjectHandle):
    """
    Class, representing GDI Pattern brush object.
    """
    object: LOGBRUSH
    
    @classmethod
    def create(cls, hbm: int | HANDLE) -> 'PatternBrush':
        """
        Create the pattern brush.
        """
        brush = cls(CreatePatternBrush(hbm))
        if not brush.value:
            raise WinException()
        return brush
    
class Font(GDIObjectHandle):
    """
    Class, representing GDI Font object.
    """
    object: LOGFONTW
    
    @classmethod
    def create(cls, name: str, height: int, width: int = 0, 
               escapement: int = 0, orientation: int = 0,
               weight: int = FW_DONTCARE, italic: bool = False,
               underline: bool = False, strike_out: bool = False,
               charset: int = DEFAULT_CHARSET, 
               out_precision: int = OUT_DEFAULT_PRECIS,
               clip_precision: int = CLIP_DEFAULT_PRECIS,
               quality: int = DEFAULT_QUALITY, 
               pitch_and_family: int = DEFAULT_PITCH | FF_DONTCARE) -> 'Font':
        font = cls(
            CreateFontW(
                height, width, escapement,
                orientation, weight, italic,
                underline, strike_out, charset,
                out_precision, clip_precision,
                quality, pitch_and_family, name)
            )
        if not font.value:
            raise WinException()
        return font
    
    @classmethod
    def indirect(cls, logfont: LOGFONTW) -> 'Font':
        font = cls(CreateFontIndirectW(logfont.ref()))
        if not font.value:
            raise WinException()
        return font

class TextMetric(TEXTMETRICW):
    @property
    def height(self) -> int:
        return self.tmHeight
    
    @height.setter
    def height(self, height: int):
        self.tmHeight = height
    
    @property
    def ascent(self) -> int:
        return self.tmAscent
    
    @ascent.setter
    def ascent(self, ascent: int):
        self.tmAscent = ascent
    
    @property
    def descent(self) -> int:
        return self.tmDescent
    
    @descent.setter
    def descent(self, descent: int):
        self.tmDescent = descent
    
    @property
    def internal_leading(self) -> int:
        return self.tmInternalLeading
    
    @internal_leading.setter
    def internal_leading(self, internal_leading: int):
        self.tmInternalLeading = internal_leading
    
    @property
    def external_leading(self) -> int:
        return self.tmExternalLeading
    
    @external_leading.setter
    def external_leading(self, external_leading: int):
        self.tmExternalLeading = external_leading
    
    @property
    def average_char_width(self) -> int:
        return self.tmAveCharWidth
    
    @average_char_width.setter
    def average_char_width(self, average_char_width: int):
        self.tmAveCharWidth = average_char_width
    
    @property
    def max_char_width(self) -> int:
        return self.tmMaxCharWidth
    
    @max_char_width.setter
    def max_char_width(self, max_char_width: int):
        self.tmMaxCharWidth = max_char_width
    
    @property
    def weight(self) -> int:
        return self.tmWeight
    
    @weight.setter
    def weight(self, weight: int):
        self.tmWeight = weight
    
    @property
    def overhang(self) -> int:
        return self.tmOverhang
    
    @overhang.setter
    def overhang(self, overhang: int):
        self.tmOverhang = overhang
    
    @property
    def charset(self) -> int:
        return self.tmCharSet
    
    @charset.setter
    def charset(self, charset: int):
        self.tmCharSet = charset
    
    @property
    def digitized_aspect_x(self) -> int:
        return self.tmDigitizedAspectX
    
    @digitized_aspect_x.setter
    def digitized_aspect_x(self, digitized_aspect_x: int):
        self.tmDigitizedAspectX = digitized_aspect_x
    
    @property
    def digitized_aspect_y(self) -> int:
        return self.tmDigitizedAspectY
    
    @digitized_aspect_y.setter
    def digitized_aspect_y(self, digitized_aspect_y: int):
        self.tmDigitizedAspectY = digitized_aspect_y
    
    @property
    def digitized_aspect(self) -> tuple[int, int]:
        return self.digitized_aspect_x, self.digitized_aspect_y
    
    @digitized_aspect.setter
    def digitized_aspect(self, digitized_aspect: GraphicUtils.Point):
        self.digitized_aspect_x, self.digitized_aspect_y = GraphicUtils.point_tuple(digitized_aspect)
    
    @property
    def first_char(self) -> str:
        return self.tmFirstChar
    
    @first_char.setter
    def first_char(self, first_char: str):
        self.tmFirstChar = first_char
    
    @property
    def last_char(self) -> str:
        return self.tmLastChar
    
    @last_char.setter
    def last_char(self, last_char: str):
        self.tmLastChar = last_char
    
    @property
    def default_char(self) -> str:
        return self.tmDefaultChar
    
    @default_char.setter
    def default_char(self, default_char: str):
        self.tmDefaultChar = default_char
    
    @property
    def break_char(self) -> str:
        return self.tmBreakChar
    
    @break_char.setter
    def break_char(self, break_char: str):
        self.tmBreakChar = break_char
        
    @property
    def italic(self) -> bool:
        return self.tmItalic == TRUE
    
    @italic.setter
    def italic(self, italic: bool):
        self.tmItalic = italic
        
    @property
    def underline(self) -> bool:
        return self.tmUnderlined == TRUE
    
    @underline.setter
    def underline(self, underline: bool):
        self.tmUnderlined = underline
        
    @property
    def strike_out(self) -> bool:
        return self.tmStruckOut == TRUE
    
    @strike_out.setter
    def strike_out(self, strike_out: bool):
        self.tmStruckOut = strike_out
    
    @property
    def pitch_and_family(self) -> int:
        return self.tmPitchAndFamily
    
    @pitch_and_family.setter
    def pitch_and_family(self, pitch_and_family: int):
        self.tmPitchAndFamily = pitch_and_family
        
    @property
    def pitch(self) -> int:
        return self.pitch_and_family & 0x0F
    
    @pitch.setter
    def pitch(self, pitch: int):
        self.pitch_and_family = (pitch << 4) | self.family
    
    @property
    def family(self) -> int:
        return self.pitch_and_family & 0xF0
    
    @family.setter
    def family(self, family: int):
        self.pitch_and_family = (self.pitch << 4) | family

class Logfont(LOGFONTW):
    metric: TEXTMETRICW | None
    type: int | None
    
    def __new__(cls, *args, **kwargs):
        self = super().__new__(cls, *args, **kwargs)
        self.metric = None
        self.type = None
        return self

    @property
    def name(self) -> str:
        return self.lfFaceName.value
    
    @name.setter
    def name(self, name: str):
        self.lfFaceName.value = name
    
    @property
    def width(self) -> int:
        return self.lfWidth
    
    @width.setter
    def width(self, width: int):
        self.lfWidth = width
    
    @property
    def height(self) -> int:
        return self.lfHeight
    
    @height.setter
    def height(self, height: int):
        self.lfHeight = height
        
    @property
    def weight(self) -> int:
        return self.lfWeight
    
    @weight.setter
    def weight(self, weight: int):
        self.lfWeight = weight
        
    @property
    def escapement(self) -> int:
        return self.lfEscapement
    
    @escapement.setter
    def escapement(self, escapement: int):
        self.lfEscapement = escapement
        
    @property
    def orientation(self) -> int:
        return self.lfOrientation
    
    @orientation.setter
    def orientation(self, orientation: int):
        self.lfOrientation = orientation
    
    @property
    def italic(self) -> bool:
        return self.lfItalic == TRUE
    
    @italic.setter
    def italic(self, italic: bool):
        self.lfItalic = italic
        
    @property
    def underline(self) -> bool:
        return self.lfUnderline == TRUE
    
    @underline.setter
    def underline(self, underline: bool):
        self.lfUnderline = underline
        
    @property
    def strike_out(self) -> bool:
        return self.lfStrikeOut == TRUE
    
    @strike_out.setter
    def strike_out(self, strike_out: bool):
        self.lfStrikeOut = strike_out
        
    @property
    def quality(self) -> int:
        return self.lfQuality
    
    @quality.setter
    def quality(self, quality: int):
        self.lfQuality = quality
        
    @property
    def charset(self) -> int:
        return self.lfCharSet
    
    @charset.setter
    def charset(self, charset: int):
        self.lfCharSet = charset
        
    @property
    def pitch_and_family(self) -> int:
        return self.lfPitchAndFamily
    
    @pitch_and_family.setter
    def pitch_and_family(self, pitch_and_family: int):
        self.lfPitchAndFamily = pitch_and_family
        
    @property
    def out_precision(self) -> int:
        return self.lfOutPrecision
    
    @out_precision.setter
    def out_precision(self, out_precision: int):
        self.lfOutPrecision = out_precision
        
    @property
    def clip_precision(self) -> int:
        return self.lfClipPrecision
    
    @clip_precision.setter
    def clip_precision(self, clip_precision: int):
        self.lfClipPrecision = clip_precision
        
    @classmethod
    def enumerate(cls, dc: int | HANDLE | None = None, charset: int = DEFAULT_CHARSET, name: str | None = None,
                  pitch: int = DEFAULT_PITCH, family: int = FF_DONTCARE, 
                  type: int = RASTER_FONTTYPE | DEVICE_FONTTYPE | TRUETYPE_FONTTYPE) -> list[Self]:
        """
        Enumerate the all logical font families available in System / Device context.
        """
        lfParameter = Logfont()
        lfParameter.charset = charset
        if name is not None:
            lfParameter.name = name
        families = []
        def font_enum_proc(plf: IPointer[LOGFONTW], ptm: IPointer[TEXTMETRICW], font_type: int, parameter: int) -> int:
            if not (type & font_type):
                return TRUE
            lf = i_cast_value(plf, cls)
            if pitch != DEFAULT_PITCH and lf.pitch != pitch:
                return TRUE
            if family != FF_DONTCARE and lf.family != family:
                return TRUE
            tm = i_cast_value(ptm, TextMetric)
            font = lf.copy()
            font.metric = tm.copy()
            font.type = font_type
            families.append(font)
            return TRUE
        if dc is None:
            dc = DC.create_compatible(None)
        EnumFontFamiliesExW(dc, lfParameter.ref(), FONTENUMPROCW(font_enum_proc), 0, 0)
        return families
    
    def __repr__(self) -> str:
        return f'<win.abs.core.handle.Logfont "{self.name}">'
    
    @property
    def pitch(self) -> int:
        return self.pitch_and_family & 0x0F
    
    @pitch.setter
    def pitch(self, pitch: int):
        self.pitch_and_family = (pitch << 4) | self.family
    
    @property
    def family(self) -> int:
        return self.pitch_and_family & 0xF0
    
    @family.setter
    def family(self, family: int):
        self.pitch_and_family = (self.pitch << 4) | family

class Region(GDIObjectHandle):
    """
    Class, representing GDI Region object.
    """
    
    def offset(self, dx: int, dy: int):
        """
        Offset the region to given delta X and delta Y.
        """
        
        if not OffsetRgn(self, dx, dy):
            raise WinException()
    
    def __contains__(self, point: GraphicUtils.Point) -> bool:
        x, y = GraphicUtils.point_tuple(point)
        return PtInRegion(self, x, y)
    
    @overload
    @classmethod
    def rect(cls, rc: RECT) -> 'Region':
        """
        Create the rectangle region.
        """
    
    @overload
    @classmethod
    def rect(cls, x1: int, y1: int, x2: int, y2: int, *args) -> 'Region': 
        """
        Create the rectangle region.
        """
    
    @classmethod
    def rect(cls, rc, *args) -> 'Region':
        rgn = cls()
        
        if isinstance(rc, int):
            rgn.value = CreateRectRgn(rc, *args)
        else:
            rgn.value = CreateRectRgnIndirect(byref(rc))
        
        if not rgn.value:
            raise WinException()
        
        return rgn
    
    @overload
    @classmethod
    def elliptic(cls, rc: RECT) -> 'Region': 
        """
        Create the elliptic region.
        """
    
    @overload
    @classmethod
    def elliptic(cls, x1: int, y1: int, x2: int, y2: int, *args) -> 'Region':
        """
        Create the elliptic region.
        """
    
    @classmethod
    def elliptic(cls, rc, *args) -> 'Region':
        rgn = cls()
        
        if isinstance(rc, int):
            rgn.value = CreateEllipticRgn(rc, *args)
        else:
            rgn.value = CreateEllipticRgnIndirect(byref(rc))
        
        if not rgn.value:
            raise WinException()
        
        return rgn
    
    @classmethod
    def polygon(cls, points: GraphicUtils.PointArray, mode: int) -> 'Region':
        """
        Create the polygonal region.
        """
        
        rgn = cls(CreatePolygonRgn(GraphicUtils.point_array(points), len(points), mode))
        
        if not rgn.value:
            raise WinException()
        
        return rgn
    
    @overload
    @classmethod
    def round_rect(cls, rc: RECT, w: int, h: int) -> 'Region': 
        """
        Create the round rectangle region.
        """
    
    @overload
    @classmethod
    def round_rect(cls, x1: int, y1: int, x2: int, y2: int, w: int, h: int, *args) -> 'Region': 
        """
        Create the round rectangle region.
        """
    
    @classmethod
    def round_rect(cls, var, *args) -> 'Region':
        rgn = cls()
        
        if isinstance(var, int):
            rgn.value = CreateRoundRectRgn(var, *args)
        else:
            rc: RECT = var
            rgn.value = CreateRoundRectRgn(rc.left, rc.top, rc.right, rc.bottom, *args)
        
        if not rgn.value:
            raise WinException()
        
        return rgn
    
    @classmethod
    def poly_polygon(cls, points: GraphicUtils.PointArray, point_counts: Iterable[int], mode: int):
        """
        Create the poly-polygonal region.
        """
        
        pPoints = (POINT * len(points))(*points)
        cPointCount = len(point_counts)
        pcPoints = (INT * cPointCount)(*point_counts)
        rgn = cls(CreatePolyPolygonRgn(pPoints), pcPoints, cPointCount, mode)
        
        if not rgn.value:
            raise WinException()
        
        return rgn
    
    @property
    def box(self) -> tuple[Rect, int]:
        box = Rect()
        complexity = GetRgnBox(self, box.ref())
        if not complexity:
            raise WinException()
        return box, complexity

class IconInfo(ICONINFO):
    """
    Class, representing icon info.
    """
    
    _foreign_owner: bool
    
    def __init__(self, *args):
        super().__init__(*args)
        self._foreign_owner = False
    
    @classmethod
    def foreign_owner(cls, ii: ICONINFO = NULL) -> 'IconInfo':
        if ii is not NULL:
            info = i_cast_structure(ii, IconInfo)
        else:
            info = IconInfo()
        info._foreign_owner = True
        return info
    
    @property
    def is_icon(self) -> bool:
        return self.fIcon == TRUE
    
    @is_icon.setter
    def is_icon(self, is_icon: bool):
        self.fIcon = is_icon
        
    @property
    def hotspot_x(self) -> int:
        return self.xHotspot
    
    @hotspot_x.setter
    def hotspot_x(self, hotspot_x: int):
        self.xHotspot = hotspot_x
        
    @property
    def hotspot_y(self) -> int:
        return self.yHotspot
    
    @hotspot_y.setter
    def hotspot_y(self, hotspot_y: int):
        self.yHotspot = hotspot_y
        
    @property
    def mask(self) -> 'Bitmap':
        return Bitmap.foreign_owner(self.hbmMask)
    
    @mask.setter
    def mask(self, mask: int | HANDLE):
        self.hbmMask = mask
        
    @property
    def color(self) -> 'Bitmap':
        return Bitmap.foreign_owner(self.hbmColor)
    
    @color.setter
    def color(self, color: int | HANDLE):
        self.hbmColor = color
        
    def __del__(self):
        if not self._foreign_owner:
            self.color.close()
            self.mask.close()

class ICONDIR(CStructure):
    _fields_ = [
        ('idReserved', WORD),
        ('idType', WORD),
        ('idCount', WORD)
    ]
    idReserved: int
    idType: int
    idCount: int

class ICONDIRENTRY(CStructure):
    _fields_ = [
        ('nWidth', BYTE),
        ('nHeight', BYTE),
        ('nNumColorsInPalette', BYTE),
        ('nReserved', BYTE),
        ('nNumColorPlanes', WORD),
        ('nBitsPerPixel', WORD),
        ('nDataLength', ULONG),
        ('nOffset', ULONG)
    ]
    nWidth: int
    nHeight: int
    nNumColorsInPalette: int
    nReserved: int
    nNumColorPlanes: int
    nBitsPerPixel: int
    nDataLength: int
    nOffset: int

class Icon(Handle):
    """
    Class, representing Win32 ICO icon.
    """
    
    def close(self):
        DestroyIcon(self)
        self._closed = True
        
    @property
    def icon_info(self) -> IconInfo:
        ii = IconInfo()
        if not GetIconInfo(self, ii.ref()):
            raise WinException()
        return ii
    
    @property
    def icon_info_ex(self) -> ICONINFOEXW:
        iiex = ICONINFOEXW()
        if not GetIconInfoExW(self, iiex.ref()):
            raise WinException()
        return iiex
    
    @classmethod
    def from_bitmap(self, bitmap: int | HANDLE, mask: int | Color.IConvertibleColor | None = None) -> 'Icon':
        if not isinstance(bitmap, Bitmap):
            bitmap = Bitmap.foreign_owner(bitmap)
        
        bm = bitmap.object
        mask_bitmap = Bitmap.create(bm.bmWidth, bm.bmHeight, bit_count=1)
        
        with DC.create_compatible(NULL) as bitmapDC, DC.create_compatible(NULL) as maskDC:
            with bitmapDC.select_ex(bitmap), maskDC.select_ex(mask_bitmap):
                if mask is not None:
                    bitmapDC.bk_color = mask
                    maskDC.bit_blt(0, 0, 0, 0, bm.bmWidth, bm.bmHeight, bitmapDC, SRCCOPY)
                else:
                    maskDC.bit_blt(0, 0, 0, 0, bm.bmWidth, bm.bmHeight, bitmapDC, SRCCOPY)
        
        info = IconInfo()
        info.is_icon = True
        info.color = bitmap
        info.mask = mask_bitmap
        
        icon = Icon()
        icon.value = CreateIconIndirect(info.ref())
        
        if not icon.value:
            raise WinException()
        
        return icon
    
    @classmethod
    def from_icon(cls, path: str, width: int = 0, height: int = 0) -> 'Icon':
        """
        Create an icon from ICO file.
        """
        
        icon = cls()
        icon.value = LoadImageW(
            NULL, path, IMAGE_ICON, width, height, 
            LR_LOADFROMFILE | LR_DEFAULTSIZE)
        
        if not icon.value:
            raise WinException()
        
        return icon
    
    @classmethod
    def load(cls, id: int, hInst: int = NULL) -> 'Icon':
        """
        Load an icon from resource.
        """
        
        icon = cls.foreign_owner(LoadIconW(hInst, i_cast(id, LPCWSTR)))
        
        if not icon.value:
            raise WinException()
        
        return icon
    
    @classmethod
    def indirect(cls, info: ICONINFO) -> Self:
        """
        Create the Icon by indirect color and mask bitmaps.
        """
        hIcon = CreateIconIndirect(info.ref())
        if not hIcon: raise WinException()
        return cls(hIcon)
    
class CursorMeta(Icon.__class__):
    @property
    def position(cls) -> tuple[int, int]:
        pt = POINT()
        if not GetCursorPos(byref(pt)):
            raise WinException()
        return (pt.x, pt.y)
    
    @position.setter
    def position(cls, position: GraphicUtils.Point):
        x, y = GraphicUtils.point_tuple(position)
        if not SetCursorPos(x, y):
            raise WinException()
        
    @property
    def x(cls) -> int:
        return cls.position[0]
    
    @x.setter
    def x(cls, x: int):
        cls.position = (x, cls.y) 
        
    @property
    def y(cls) -> int:
        return cls.position[1]
    
    @y.setter
    def y(cls, y: int):
        cls.position = (cls.x, y)
    
class Cursor(Icon, metaclass=CursorMeta):
    """
    Class, representing cursor.
    """
    
    def close(self):
        DestroyCursor(self)
        self._closed = True
    
    @classmethod
    def show(cls):
        ShowCursor(TRUE)
        
    @classmethod
    def hide(cls):
        ShowCursor(FALSE)
    
    @classmethod
    def set(cls, cursor: int | HANDLE) -> 'Cursor':
        return Cursor.foreign_owner(SetCursor(cursor))
        
    @classmethod
    def get(cls) -> 'Cursor':
        return Cursor.foreign_owner(GetCursor())
    
    @classmethod
    def load(cls, id: int, hInst: int = NULL) -> 'Cursor':
        """
        Load the cursor from resource.
        """
        icon = cls.foreign_owner(LoadCursorW(hInst, i_cast(id, LPCWSTR)))
        
        if not icon.value:
            raise WinException()
        
        return icon
    
    @classmethod
    def from_cursor(cls, path: str, width: int = 0, height: int = 0) -> 'Cursor':
        """
        Create the cursor from CUR/ANI/ICO file.
        """
        
        cursor = cls()
        cursor.value = LoadImageW(
            NULL, path, IMAGE_CURSOR, width, height, 
            LR_LOADFROMFILE | LR_DEFAULTSIZE)
        
        if not cursor.value:
            raise WinException()
        
        return cursor
    
class Palette(GDIObjectHandle):
    """
    Class, representing the GDI palette.
    """
    
    @classmethod
    def create(cls, entries: Iterable[PALETTEENTRY]) -> 'Palette':
        """
        Create the palette.
        """
        
        palNumEntries = len(entries)
        
        lp = LOGPALETTE.allocate(LOGPALETTE.size() + PtrArithmetic.size(PALETTEENTRY, palNumEntries))
        lp.palVersion = 0x300
        lp.palNumEntries = len(entries)
        
        for i, entry in enumerate(entries):
            lp.palPalEntry[i] = entry
        
        palette = cls(CreatePalette(lp.ref()))
        if not palette.value:
            raise WinException()
        
        return palette

class BitmapDesc(BITMAP):
    @property
    def type(self) -> int:
        return self.bmType
    
    @type.setter
    def type(self, type: int):
        self.bmType = type
    
    @property
    def width(self) -> int:
        return self.bmWidth
    
    @width.setter
    def width(self, width: int):
        self.bmWidth = width
    
    @property
    def height(self) -> int:
        return self.bmHeight
    
    @height.setter
    def height(self, height: int):
        self.bmHeight = height
    
    @property
    def width_bytes(self) -> int:
        return self.bmWidth
    
    @width_bytes.setter
    def width_bytes(self, width_bytes: int):
        self.bmWidthBytes = width_bytes
    
    @property
    def planes(self) -> int:
        return self.bmPlanes
    
    @planes.setter
    def planes(self, planes: int):
        self.bmPlanes = planes
    
    @property
    def bpp(self) -> int:
        return self.bmBitsPixel
    
    @bpp.setter
    def bpp(self, bpp: int):
        self.bmBitsPixel = bpp
    
    @property
    def bits(self) -> MemoryIO:
        return MemoryIO(self.bmBits, self.bmWidthBytes * self.bmHeight)

class Bitmap(GDIObjectHandle):
    """
    Class, representing the GDI Bitmap object.
    """
    object: BitmapDesc
    
    @classmethod
    def create(cls, width: int, height: int, planes: int = 1, bit_count: int = 32, bits = NULL) -> Self:
        """
        Create the bitmap by width/height, optionally planes, bpp and bits.
        """
        
        bitmap = cls()
        if width != -1 and height != -1:
            bitmap.value = CreateBitmap(width, height, planes, bit_count, bits)
            if not bitmap.value: raise WinException()
        return bitmap
    
    @classmethod
    def from_icon(cls, icon: int | HANDLE) -> 'Bitmap':
        """
        Create the bitmap from ICO icon.
        """
        
        with DC.get().create_compatible() as dc:
            if not isinstance(icon, Icon):
                icon = Icon.foreign_owner(icon)
            
            info = icon.icon_info
            mask = info.mask
            bm = mask.object
            
            width = bm.bmWidth
            height = bm.bmHeight
            
            if not info.color:
                height //= 2
            
            bitmap = dc.create_compatible_bitmap(width, height)
            
            with dc.select_ex(bitmap):
                dc.draw_icon(0, 0, width, height, icon)
            
            return bitmap
        
    @classmethod
    def load(self, path: str) -> 'Bitmap':
        """
        Load bitmap from path.
        """
        bitmap = Bitmap(LoadImage(NULL, path, IMAGE_BITMAP, 0, 0, LR_LOADFROMFILE))
        if not bitmap.value:
            raise WinException()
        return bitmap
    
    def copy(self, size: GraphicUtils.Size = (0, 0), flags: int = 0) -> Self:
        """
        Copy the bitmap.
        """
        width, height = GraphicUtils.size_tuple(size)
        instance = self.__class__(CopyImage(self, IMAGE_BITMAP, width, height, flags))
        if not instance: raise WinException()
        return instance
    
    def clip(self, rect: Rect) -> 'Bitmap':
        """
        Clip the bitmap in desired rectangle.
        """
        with DC.get() as screen_dc:
            with screen_dc.create_compatible() as new_dc:
                with screen_dc.create_compatible() as old_dc:
                    new = screen_dc.create_compatible_bitmap(rect.width, rect.height)
                    with new_dc.select_ex(new):
                        with old_dc.select_ex(self):
                            new_dc.bit_blt(0, 0, rect.x, rect.y, rect.width, rect.height, old_dc, SRCCOPY)
                    return new
                
    @classmethod
    def section(cls, info: BITMAPINFO,
                memory: MemoryIO,
                usage: int = DIB_RGB_COLORS, 
                dc: int | HANDLE = NULL,
                section: int | HANDLE = NULL,
                offset: int = 0) -> Self:
        """
        Create the DIB Section Bitmap.
        """
        
        pv = PVOID()
        hBitmap = CreateDIBSection(dc, info.ref(), usage, byref(pv), section, offset)
        if not hBitmap: 
            raise WinException()
        width = info.bmiHeader.biWidth
        height = abs(info.bmiHeader.biHeight)
        size = (((width*info.bmiHeader.biBitCount+31)>>5)<<2)*height
        
        memory.memory_address = pv.value
        memory.memory_position = 0
        memory.memory_size = size
        
        return cls(hBitmap)
    
    @classmethod
    def from_memory(cls, width: int, height: int, bits: TUnion['ReadableBuffer', io.BytesIO]) -> Self:
        if isinstance(bits, io.BytesIO):
            bits = bits.read()
        else:
            bits = bytes(bits)
        return cls.create(width, height, bits=bits)

class PaintDC(DC):
    """
    Class, representing GDI device context for window painting.
    """
    
    paint_struct: PAINTSTRUCT
    _hwnd: int | HWND
    
    def __init__(self, hwnd: int | HWND):
        super().__init__()
        self.paint_struct = PAINTSTRUCT()
        self._hwnd = hwnd
        self.value = BeginPaint(hwnd, self.paint_struct.ref())
        if not self.value:
            raise WinException()
        
    def close(self):
        if not EndPaint(self._hwnd, self.paint_struct.ref()):
            raise WinException()
        self._closed = True

class GLContext(Handle):
    """
    Class, representing the OpenGL context.
    """
    
    _current: bool
    
    def __init__(self, *args):
        super().__init__(*args)
        self._current = False
    
    @classmethod
    def current(self, hDC: int | HANDLE) -> 'GLContext':
        """
        Create the OpenGL context and make it current.
        """
        
        hGLCtx = wglCreateContext(hDC)
        if not hGLCtx:
            raise WinException()
        return GLContext.current_external(hDC, hGLCtx).owned_current(True)
    
    @classmethod
    def current_external(self, hDC: int | HANDLE, hGLCtx: int | HANDLE) -> 'GLContext':
        """
        Make OpenGL context current.
        """
        
        glCtx = GLContext(hGLCtx)
        if not wglMakeCurrent(hDC, hGLCtx):
            raise WinException()
        return glCtx
    
    def set_current(self, hDC: int | HANDLE):
        """
        Make the OpenGL context current.
        """
        if not wglMakeCurrent(hDC, self):
            raise WinException()
    
    def owned_current(self, value: bool):
        """
        Exchange the "current" state of context owning to local or foreign.
        """
        
        self._current = value
        return self
    
    def close(self):
        if self._current:
            wglMakeCurrent(NULL, NULL)
        wglDeleteContext(self)
        self._closed = True
        
    def share(self, context: int | HANDLE):
        if not wglShareLists(self, context):
            raise WinException()

EVENT_ALL_ACCESS = 0x1F0003
EVENT_MODIFY_STATE = 0x2
INFINITE = 0xffffffff

class Event(Handle):
    """
    Class, representing Win32 Event.
    """
    
    @classmethod
    def create(cls, name: str = None, initial: bool = False, manual_reset: bool = True, 
               security_attributes: SECURITY_ATTRIBUTES = NULL, access: int = EVENT_ALL_ACCESS) -> 'Event':
        if name is not None and not name.startswith('\\'):
            name = '\\Local\\' + name
        pSecurityAttributes = security_attributes.ref() if security_attributes is not NULL else NULL
        flags = 0
        if initial:
            flags |= CREATE_EVENT_INITIAL_SET
        if manual_reset:
            flags |= CREATE_EVENT_MANUAL_RESET
        event = cls(CreateEventExW(pSecurityAttributes, name, flags, access))
        if not event.value:
            raise WinException()
        return event
    
    @classmethod
    def open(cls, name: str, access: int = EVENT_MODIFY_STATE | SYNCHRONIZE, inherit_handle: bool = False) -> 'Event':
        """
        Open event by its name.
        """
        if not name.startswith('\\'):
            name = '\\Local\\' + name
        event = cls(OpenEventW(access, inherit_handle, name))
        if not event.value:
            raise WinException()
        return event
    
    def close(self):
        CloseHandle(self)
        self._closed = True
    
    def trigger(self):
        """
        Trigger event.
        """
        SetEvent(self)
    
    def reset(self):
        """
        Reset event.
        """
        ResetEvent(self)
        
    def wait(self, time: int=INFINITE):
        """
        Wait for given time at event.
        """
        Abs.Synchronization.wait(time, self)
        
class CriticalSection(RTL_CRITICAL_SECTION):
    """
    Class, representing Win32 Critical section.
    """
    
    def __init__(self):
        InitializeCriticalSection(byref(self))
        
    def __del__(self):
        DeleteCriticalSection(byref(self))
        
    def __enter__(self):
        self.enter()
        
    def __exit__(self, *_):
        self.leave()
        
    def enter(self):
        """
        Enter critical section.
        """
        EnterCriticalSection(byref(self))
        
    def leave(self):
        """
        Leave critical section.
        """
        LeaveCriticalSection(byref(self))
        
class Semaphore(Handle):
    """
    Class, representing Win32 Semaphore.
    """
    
    @classmethod
    def create(cls, name: str = None, initial: int = 32, maximum: int = 32, access: int = SEMAPHORE_ALL_ACCESS,
               security_attributes: SECURITY_ATTRIBUTES = NULL) -> 'Event':
        if name is not None and not name.startswith('\\'):
            name = '\\Local\\' + name
        pSecurityAttributes = security_attributes.ref() if security_attributes is not NULL else NULL
        event = cls(CreateSemaphoreExW(pSecurityAttributes, initial, maximum, name, 0, access))
        if not event.value:
            raise WinException()
        return event
    
    @classmethod
    def open(cls, name: str, inherit_handle: bool=False, access: int=SEMAPHORE_MODIFY_STATE | SYNCHRONIZE) -> 'Semaphore':
        """
        Open semaphore by its name.
        """
        if name is not None and not name.startswith('\\'):
            name = '\\Local\\' + name
        event = cls(OpenSemaphoreW(access, inherit_handle, name))
        if not event.value:
            raise WinException()
        return event
    
    def __enter__(self):
        self.wait()
        
    def __exit__(self, *_):
        self.release()
    
    def release(self, count: int = 1):
        """
        Release semaphore.
        """
        if not ReleaseSemaphore(self, count, NULL):
            raise WinException()
        
    def wait(self, time: int=INFINITE):
        """
        Wait for semaphore signal state.
        """
        Abs.Synchronization.wait(time, self)
    
    def close(self):
        CloseHandle(self)
        self._closed = True

from win.commdlg import CommDlgExtendedError

class CommonDialogError(Exception):
    """
    Error class for CommonDialog32-specific errors.
    """
    
    def __init__(self, err: int | None = None):
        if err is None:
            err = CommDlgExtendedError()
        if err == 0xffff: # CDERR_DIALOGFAILURE
            hr = E_FAIL
        elif err == 0x0006: # CDERR_FINDRESFAILURE
            hr = DISP_E_MEMBERNOTFOUND
        elif err == 0x0002: # CDERR_INITIALIZATION
            hr = E_OUTOFMEMORY # oftenly
        elif err == 0x0007: # CDERR_LOADRESFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x0005: # CDERR_LOADSTRFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x0008: # CDERR_LOCKRESFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x0009: # CDERR_MEMALLOCFAILURE
            hr = E_OUTOFMEMORY
        elif err == 0x000A: # CDERR_MEMLOCKFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x0004: # CDERR_NOHINSTANCE
            hr = E_INVALIDARG # invalid argument
        elif err == 0x000B: # CDERR_NOHOOK
            hr = E_INVALIDARG # invalid argument
        elif err == 0x0003: # CDERR_NOTEMPLATE
            hr = E_INVALIDARG # invalid argument
        elif err == 0x000C: # CDERR_REGISTERMSGFAIL
            hr = E_FAIL # generic fail
        elif err == 0x0001: # CDERR_STRUCTSIZE
            hr = E_INVALIDARG # invalid argument
        elif err == 0x100A: # PDERR_CREATEICFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x100C: # PDERR_DEFAULTDIFFERENT
            hr = E_INVALIDARG # invalid argument
        elif err == 0x1009: # PDERR_DNDMMISMATCH
            hr = E_INVALIDARG # invalid argument
        elif err == 0x1006: # PDERR_INITFAILURE
            hr = E_FAIL
        elif err == 0x1004: # PDER_LOADDRVFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x1008: # PDERR_NODEFAULTPRN
            hr = E_INVALIDARG # invalid argument
        elif err == 0x1007: # PDERR_NODEVICES
            hr = E_FAIL # generic fail
        elif err == 0x1002: # PDERR_PARSEFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x100B: # PDERR_PRINTERNOTFOUND
            hr = MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_UNKNOWN_PRINTER_DRIVER)
        elif err == 0x1003: # PDERR_RETDEFFAILURE
            hr = E_INVALIDARG # invalid argument
        elif err == 0x1001: # PDERR_SETUPFAILURE
            hr = E_FAIL # generic fail
        elif err == 0x2002: # CFERR_MAXLESSTHANMIN
            hr = E_INVALIDARG # invalid argument
        elif err == 0x2001: # CFERR_NOFONTS
            hr = E_FAIL # generic fail
        elif err == 0x3003: # FNERR_BUFFERTOOSMALL
            hr = DISP_E_BUFFERTOOSMALL
        elif err == 0x3002: # FNERR_INVALIDFILENAME
            hr = MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_BAD_PATHNAME)
        elif err == 0x3001: # FNERR_SUBCLASSFAILURE
            hr = E_OUTOFMEMORY # error is memory-oriented
        elif err == 0x4001: # FRERR_BUFFERLENGTHZERO
            hr = E_POINTER # invalid pointer
        else:
            hr = E_FAIL # generic fail
        super().__init__(f'[{hex(err)}] {COMError(hr)}')
        
class ConvertUtil:
    @staticmethod
    def filetime_to_int(ft: FILETIME) -> int:
        return UINT64.from_address(ft.addressof()).value
    
    @staticmethod
    def filetime_to_datetime(ft: FILETIME) -> datetime.datetime:
        us = (ConvertUtil.filetime_to_int(ft) - 116444736000000000) // 10
        return datetime.datetime(1970, 1, 1) + datetime.timedelta(microseconds=us)

    @staticmethod
    def filetime_to_unix(ft: FILETIME) -> int:
        return (ConvertUtil.filetime_to_int(ft) - 116444736000000000) // 10
    
class NamedPipe(Handle):
    _connected: bool
    
    @classmethod
    def create(cls, name: str, access: int = PIPE_ACCESS_DUPLEX,
               mode: int = PIPE_TYPE_BYTE, max_instances: int = PIPE_UNLIMITED_INSTANCES,
               out_buffer_size: int = 0, in_buffer_size: int = 0, 
               security_attributes: SECURITY_ATTRIBUTES = NULL) -> 'NamedPipe':
        pipe = cls()
        pipe._connected = False
        
        if not name.startswith('\\'):
            name = '\\\\.\\pipe\\' + name 

        if security_attributes is not NULL:
            security_attributes = security_attributes.ref()
            
        pipe.value = CreateNamedPipeW(
            name, access, mode, max_instances, 
            out_buffer_size, in_buffer_size, 0, 
            security_attributes)
        if not pipe.value:
            raise WinException()
        
        return pipe
    
    def close(self):
        if self._connected:
            self.disconnect()
        CloseHandle(self)
        self._closed = True
            
    def connect(self): 
        if not ConnectNamedPipe(self, NULL):
            raise WinException()
        self._connected = True
        
    def disconnect(self):
        self._connected = False
        if not DisconnectNamedPipe(self):
            raise WinException()
        
    def read(self, size: int) -> bytes:
        buffer = create_string_buffer(size)
        nBytesRead = DWORD()
        if not ReadFile(self, buffer, size, byref(nBytesRead), NULL):
            raise WinException()
        buffer = i_cast(buffer, PTR(CHAR * nBytesRead.value)).contents
        return buffer.raw
    
    def write(self, buffer: bytes) -> int:
        buf = create_string_buffer(buffer)
        nBytesWritten = DWORD()
        if not WriteFile(self, buf, len(buf), byref(nBytesWritten), NULL):
            raise WinException()
        return nBytesWritten.value
    
    @classmethod
    def open(cls, name: str, access: int = GENERIC_READ | GENERIC_WRITE,
             share: int = 0, security_attributes: SECURITY_ATTRIBUTES = NULL,
             creation_disposition: int = OPEN_EXISTING, attributes: int = FILE_ATTRIBUTE_NORMAL,
             template_file: int | HANDLE = NULL) -> 'Pipe':
        if not name.startswith('\\'):
            name = '\\\\.\\pipe' + name
        
        if security_attributes is not NULL:
            security_attributes = security_attributes.ref()
        
        hPipe = CreateFileW(name, access, share, security_attributes, creation_disposition, attributes, template_file)
        
        if not hPipe:
            raise WinException()
        
        pipe: Pipe = cls()
        pipe.value = hPipe
        
        return pipe
    
class Pipe(Handle):
    r: int
    w: int
    
    @classmethod
    def create(cls, security_attributes: SECURITY_ATTRIBUTES = NULL, size: int = 0) -> 'Pipe':
        pipe = cls()

        if security_attributes is not NULL:
            security_attributes = security_attributes.ref()
        
        r = HANDLE()
        w = HANDLE()
        
        if not CreatePipe(byref(r), byref(w), security_attributes, size):
            raise WinException()
        
        pipe.r = r.value
        pipe.w = w.value
    
        return pipe
    
    def close(self):
        CloseHandle(self.r)
        CloseHandle(self.w)
        self._closed = True
        
    def read(self, size: int) -> bytes:
        buffer = create_string_buffer(size)
        nBytesRead = DWORD()
        if not ReadFile(self.r, buffer, size, byref(nBytesRead), NULL):
            raise WinException()
        buffer = i_cast(buffer, PTR(CHAR * nBytesRead.value)).contents
        return buffer.raw
    
    def write(self, buffer: bytes) -> int:
        buf = create_string_buffer(buffer)
        nBytesWritten = DWORD()
        if not WriteFile(self.w, buf, len(buf), byref(nBytesWritten), NULL):
            raise WinException()
        return nBytesWritten.value

DENSE1_BRUSH_CONTENT = [
    0x00, 0x00, 0x00, 0x00,
    0x44, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00,
    0x44, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00
]
DENSE2_BRUSH_CONTENT = [
    0x00, 0x00, 0x00, 0x00,
    0x22, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00,
    0x88, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00,
    0x22, 0x00, 0x00, 0x00,
    0x00, 0x00, 0x00, 0x00,
    0x88, 0x00, 0x00, 0x00
]
DENSE3_BRUSH_CONTENT = [
    0x11, 0x00, 0x00, 0x00,
    0xaa, 0x00, 0x00, 0x00,
    0x44, 0x00, 0x00, 0x00,
    0xaa, 0x00, 0x00, 0x00,
    0x11, 0x00, 0x00, 0x00,
    0xaa, 0x00, 0x00, 0x00,
    0x44, 0x00, 0x00, 0x00,
    0xaa, 0x00, 0x00, 0x00
]
DENSE4_BRUSH_CONTENT = [
    0xaa, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00,
    0xaa, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00,
    0xaa, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00,
    0xaa, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00
]
DENSE5_BRUSH_CONTENT = [
    0xee, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00,
    0xbb, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00,
    0xee, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00,
    0xbb, 0x00, 0x00, 0x00,
    0x55, 0x00, 0x00, 0x00
]
DENSE6_BRUSH_CONTENT = [
    0xff, 0x00, 0x00, 0x00,
    0xdd, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00,
    0x77, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00,
    0xdd, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00,
    0x77, 0x00, 0x00, 0x00
]
DENSE7_BRUSH_CONTENT = [
    0xff, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00,
    0xbb, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00,
    0xbb, 0x00, 0x00, 0x00,
    0xff, 0x00, 0x00, 0x00
]
FO_DENSE1BRUSH = 1
FO_DENSE2BRUSH = 2
FO_DENSE3BRUSH = 3
FO_DENSE4BRUSH = 4
FO_DENSE5BRUSH = 5
FO_DENSE6BRUSH = 6
FO_DENSE7BRUSH = 7

class FrameworkObjectManager:
    _OBJECTS: dict[int, GDIObjectHandle] = {}
    
    @classmethod
    def request(cls, index: int) -> GDIObjectHandle:
        if index not in cls._OBJECTS:
            if index == FO_DENSE1BRUSH:
                return cls._create_and_set_brush(FO_DENSE1BRUSH, DENSE1_BRUSH_CONTENT)
            elif index == FO_DENSE2BRUSH:
                return cls._create_and_set_brush(FO_DENSE2BRUSH, DENSE2_BRUSH_CONTENT)
            elif index == FO_DENSE3BRUSH:
                return cls._create_and_set_brush(FO_DENSE3BRUSH, DENSE3_BRUSH_CONTENT)
            elif index == FO_DENSE4BRUSH:
                return cls._create_and_set_brush(FO_DENSE4BRUSH, DENSE4_BRUSH_CONTENT)
            elif index == FO_DENSE5BRUSH:
                return cls._create_and_set_brush(FO_DENSE5BRUSH, DENSE5_BRUSH_CONTENT)
            elif index == FO_DENSE6BRUSH:
                return cls._create_and_set_brush(FO_DENSE6BRUSH, DENSE6_BRUSH_CONTENT)
            elif index == FO_DENSE7BRUSH:
                return cls._create_and_set_brush(FO_DENSE7BRUSH, DENSE7_BRUSH_CONTENT)
        return cls._OBJECTS[index]
    
    @classmethod
    def set(cls, index: int, object: GDIObjectHandle):
        cls._OBJECTS[index] = object
        
    @classmethod
    def _create_and_set_brush(cls, index: int, array: list[int]) -> PatternBrush:
        bitmap = Bitmap.create(8, 8, bit_count=1, bits=bytes(array))
        brush = PatternBrush.create(bitmap)
        cls._OBJECTS[index] = brush
        return brush
    
class MemoryDC(DC):
    @classmethod
    def create(cls, width: int, height: int, dc: int | HANDLE | None = None) -> Self:
        if dc is None:
            dc = DC.get()
        else:
            if not isinstance(dc, DC):
                dc = DC.foreign_owner(dc)
        compatible = dc.create_compatible()
        bitmap = dc.create_compatible_bitmap(width, height)
        compatible.select(bitmap)
        compatible._holdref_from_MemoryDC_bmp = bitmap
        return compatible
    
    @classmethod
    def bitmap_copy(cls, bitmap: Bitmap, dc: int | HANDLE | None = None) -> Self:
        if dc is None:
            dc = DC.get()
        else:
            if not isinstance(dc, DC):
                dc = DC.foreign_owner(dc)
        compatible = dc.create_compatible()
        description = bitmap.object
        bitmap = dc.create_compatible_bitmap(description.width, description.height)
        info = BitmapInfo(description.width, -description.height, description.bpp)
        dc.set_di_bits(bitmap, description.bits, info, description.height)
        compatible.select(bitmap)
        compatible._holdref_from_MemoryDC_bmp = bitmap
        return compatible
    
    @classmethod
    def bitmap(cls, bitmap: Bitmap, dc: int | HANDLE | None = None) -> Self:
        if dc is None:
            dc = DC.get()
        else:
            if not isinstance(dc, DC):
                dc = DC.foreign_owner(dc)
        compatible = dc.create_compatible()
        compatible.select(bitmap)
        compatible._holdref_from_MemoryDC_bmp = bitmap
        return compatible