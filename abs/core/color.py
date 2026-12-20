from win.wingdi import *
from win.winuser import *
from typing import TypeVar
from typing import Self
from .geom import *
from .event import *
import math

class Color:
    @classmethod
    def system(cls, index: int) -> 'Color.BGR':
        """
        Get the system color.
        """
        
        return Color.BGR(GetSysColor(index))
    
    class IConvertibleColor(IInterface):
        @interface_abstract_method
        def rgb(self) -> 'Color.RGB':
            """
            Convert color into RGB.
            """
        
        @interface_abstract_method
        def bgr(self) -> 'Color.BGR':
            """
            Convert color into BGR.
            """
        
        @interface_abstract_method
        def rgba(self) -> 'Color.RGBA':
            """
            Convert color into RGBA.
            """
        
        @interface_abstract_method
        def argb(self) -> 'Color.ARGB':
            """
            Convert color into ARGB.
            """
        
        @interface_abstract_method
        def abgr(self) -> 'Color.ABGR':
            """
            Convert color into ABGR.
            """
        
        @interface_abstract_method
        def bgra(self) -> 'Color.BGRA':
            """
            Convert color into BGRA.
            """
        
        @interface_abstract_method
        def gl(self) -> 'Color.GLColor':
            """
            Convert color into OpenGL format.
            """
        
        @interface_abstract_method
        def hsl(self) -> 'Color.HSL':
            """
            Convert color into HSL.
            """
        
        @interface_abstract_method
        def hsv(self) -> 'Color.HSV':
            """
            Convert color into HSV.
            """
            
        @interface_abstract_method
        def xyz(self) -> 'Color.XYZ':
            """
            Convert color into CIE XYZ.
            """
            
        @interface_abstract_method
        def cmyk(self) -> 'Color.CMYK':
            """
            Convert color into CMYK.
            """
        
        @interface_abstract_method
        def yuv(self) -> 'Color.YUV':
            """
            Convert color into YUV.
            """
        
        @interface_abstract_method
        def lab(self) -> 'Color.LAB':
            """
            Convert color into CIE LAB.
            """
        
        @interface_abstract_method
        def luv(self) -> 'Color.LUV':
            """
            Convert color into CIE LUV.
            """
        
        @interface_abstract_method
        def lchuv(self) -> 'Color.LCHUV':
            """
            Convert color into CIE LCHuv.
            """
        
        @interface_abstract_method
        def oklab(self) -> 'Color.OKLAB':
            """
            Convert color into OKLAB.
            """
        
        @interface_abstract_method
        def oklch(self) -> 'Color.OKLCH':
            """
            Convert color into OKLCH.
            """
        
        @interface_abstract_method
        def lms(self) -> 'Color.LMS':
            """
            Convert color into LMS.
            """
        
        @interface_abstract_method
        def hsi(self) -> 'Color.HSI':
            """
            Convert color into HSI.
            """
            
        @interface_abstract_method
        def linear_srgb(self) -> 'Color.LinearSRGB':
            """
            Convert color into Linear sRGB.
            """
        
        @interface_abstract_method
        def copy(self) -> Self:
            """
            Copy current color.
            """
    
    class IIdentifiableByColorTable(IConvertibleColor):
        id: int
        table: TUnion['Color.IColorTable', None]
    
        def __new__(cls, *args, **kwargs):
            instance = super().__new__(cls)
            instance.id = -1
            instance.table = None
            return instance
        
        @classmethod
        @interface_abstract_method
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None): ...
    
    class IColor(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        Abstract class for interfacing color functionality.
        """
        
        value: int
        
        @classmethod
        @interface_abstract_method
        def length(cls) -> int: ...
        
        def __init__(self, value: int = 0):
            if self.__class__.__qualname__ == "Color.IColor" and self.__class__.__module__ == "win.abs.core.color":
                raise RuntimeError(f"'Color.IColor.__init__' method is abstract.")
            self.value = value
        
        @interface_abstract_method
        @property
        def r(self) -> int: ...
        
        @interface_abstract_method
        @property
        def g(self) -> int: ...
        
        @interface_abstract_method
        @property
        def b(self) -> int: ...
        
        @interface_abstract_method
        @classmethod
        def color(self, r: int, g: int, b: int) -> 'Color.IColor': ...

        def rgb(self) -> 'Color.RGB':
            return Color.RGB.color(self.r, self.g, self.b)
        
        def bgr(self) -> 'Color.BGR':
            return Color.BGR.color(self.r, self.g, self.b)
        
        def rgba(self) -> 'Color.RGBA':
            return Color.RGBA.color(self.r, self.g, self.b, 0xff)
        
        def argb(self) -> 'Color.ARGB':
            return Color.ARGB.color(self.r, self.g, self.b, 0xff)
        
        def abgr(self) -> 'Color.ABGR':
            return Color.ABGR.color(self.r, self.g, self.b, 0xff)
        
        def bgra(self) -> 'Color.BGRA':
            return Color.BGRA.color(self.r, self.g, self.b, 0xff)
        
        def gl(self) -> 'Color.GLColor':
            return self.rgba().gl()
        
        def __index__(self) -> int:
            return self.value
        
        def __int__(self) -> int:
            return self.value
        
        def __str__(self) -> str:
            return format_hex(self, 6)
        
        def __repr__(self) -> str:
            return str(self)
        
        def __add__(self, value):
            return self.__class__(self.value + value)
        
        def __sub__(self, value):
            return self.__class__(self.value - value)
        
        def __mul__(self, value):
            return self.__class__(self.value * value)
        
        def __truediv__(self, value):
            return self.__class__(self.value // value)
        
        def __floordiv__(self, value):
            return self.__class__(self.value // value)
        
        def __lshift__(self, value):
            return self.__class__(self.value << value)
        
        def __rshift__(self, value):
            return self.__class__(self.value >> value)
        
        def __or__(self, value):
            return self.__class__(self.value | value)
        
        def __and__(self, value):
            return self.__class__(self.value & value)
        
        def __invert__(self):
            return self.__class__(~self.value)
        
        def __neg__(self):
            return self.__class__(-self.value)
        
        def __pos__(self):
            return self.__class__(+self.value)
        
        def __eq__(self, other: 'Color.IColor') -> bool:
            return self.value == other.value
        
        def __ne__(self, other: 'Color.IColor') -> bool:
            return self.value != other.value
        
        def hsl(self) -> 'Color.HSL':
            r_norm = self.r / 255
            g_norm = self.g / 255
            b_norm = self.b / 255
            maximum = max(r_norm, g_norm, b_norm)
            minimum = min(r_norm, g_norm, b_norm)
            delta = maximum - minimum
            if delta == 0:
                hue = 0
            elif maximum == r_norm:
                hue = (((g_norm - b_norm) / delta) % 6) / 6
            elif maximum == g_norm:
                hue = (((b_norm - r_norm) / delta) + 2) / 6
            elif maximum == b_norm:
                hue = (((r_norm - g_norm) / delta) + 4) / 6
            else:
                hue = 0
            luminance = (maximum + minimum) / 2
            if delta == 0:
                saturation = 0
            else:
                saturation = delta / (1 - abs(2 * luminance - 1))
            return Color.HSL(hue, saturation, luminance)
        
        def copy(self) -> Self:
            return self.__class__(self.value)
        
        @property
        def brightness(self) -> float:
            r = self.r / 255.0
            g = self.g / 255.0
            b = self.b / 255.0
            x = y = r
            
            if g > x:
                x = g
            if b > x:
                x = b
            if g < y:
                y = g
            if b < y:
                y = b
            
            return (x + y) / 2.0
        
        @classmethod
        def string(cls, color: str) -> Self:
            color = color.lstrip('#')
            components = []
            i = 0
            while i < len(color):
                components.append(int(color[i:i+2], 16))
                i += 2
            return cls.color(*components)
        
        def invert(self) -> 'Self':
            """
            Invert the color.
            """
            return self.__class__.color(*map(lambda x: (~x)&0xff, self))
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = cls.color(*(tuple(table._color_(table.ensure()[id]).rgba())[0:cls.length()]))
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def contrast(self) -> Self:
            """
            Get contrast white/black color.
            """
            luminance = ((0.299 * self.r) + (0.587 * self.g) + (0.114 * self.b)) / 255
            return self.__class__.from_id(Color.ID.Black) if luminance > 0.5 else self.__class__.from_id(Color.ID.White)
        
        def dark(self) -> bool:
            """
            Check if the color is dark.
            """
            luminance = ((0.299 * self.r) + (0.587 * self.g) + (0.114 * self.b)) / 255
            return luminance <= 0.5
        
        def hsv(self) -> 'Color.HSV':
            r_norm = self.r / 255
            g_norm = self.g / 255
            b_norm = self.b / 255
            maximum = max(r_norm, g_norm, b_norm)
            minimum = min(r_norm, g_norm, b_norm)
            delta = maximum - minimum
            if delta == 0:
                hue = 0
            elif maximum == r_norm:
                hue = (((g_norm - b_norm) / delta) % 6) / 6
            elif maximum == g_norm:
                hue = (((b_norm - r_norm) / delta) + 2) / 6
            elif maximum == b_norm:
                hue = (((r_norm - g_norm) / delta) + 4) / 6
            else:
                hue = 0
            value = maximum
            if maximum == 0:
                saturation = 0
            else:
                saturation = delta / maximum
            return Color.HSV(hue, saturation, value)
        
        def xyz(self) -> 'Color.XYZ':
            r, g, b = self.r, self.g, self.b
            r, g, b = map(lambda c: c / 255, (r, g, b))
            r, g, b = map(lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4, (r, g, b))
            x = 0.4124564 * r + 0.3575761 * g + 0.1804375 * b
            y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
            z = 0.0193339 * r + 0.1191920 * g + 0.9503041 * b
            return Color.XYZ(x, y, z)
        
        def cmyk(self) -> 'Color.CMYK':
            r, g, b = self.r, self.g, self.b
            r, g, b = map(lambda x: x / 255, (r, g, b))
            k = 1 - max(r, g, b)
            c = (1 - r - k) / (1 - k)
            m = (1 - g - k) / (1 - k)
            y = (1 - b - k) / (1 - k)
            return Color.CMYK(round(c * 100), round(m * 100), round(y * 100), round(k * 100))
        
        def yuv(self) -> 'Color.YUV':
            r, g, b = self.r, self.g, self.b
            r, g, b = map(lambda x: x / 255, (r, g, b))
            y = 0.299 * r + 0.587 * g + 0.114 *  b
            u = 0.492 * (b - y)
            v = 0.877 * (r - y)
            return Color.YUV(round(y * 255), round(u * 255), round(v * 255))
        
        def lab(self) -> 'Color.LAB':
            return self.xyz().lab() 
        
        def luv(self) -> 'Color.LUV':
            return self.xyz().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.luv().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.xyz().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.oklab().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.xyz().lms()
        
        def hsi(self) -> 'Color.HSI':
            r, g, b = map(lambda x: x / 255, (self.r, self.g, self.b))
            i = (r + g + b) / 3
            s = 1 - (min(r, g, b) / i) if i != 0 else 0
            theta = math.acos((0.5 * ((r - g) + (r - b))) / ((((r - g) ** 2) + (r - b) * (g - b)) ** 0.5)) * (180 / math.pi) if not (r == g == b) else 0.0
            h = 360.0 - theta if b > g else theta
            return Color.HSI(h, s, i)

    class IColorAlpha(IColor):
        """
        Abstract class for interfacing color functionality with alpha channel.
        """
        
        def __init__(self, value: int = 0):
            if self.__class__.__qualname__ == "Color.IColorAlpha" and self.__class__.__module__ == "win.abs.core.color":
                raise RuntimeError(f"'Color.IColorAlpha.__init__' method is abstract.")
            super().__init__(value)
            self.on_a_changed = MultiEvent()
        
        @interface_abstract_method
        @property
        def a(self) -> int: ...
        
        @interface_abstract_method
        @classmethod
        def color(self, r: int, g: int, b: int, a: int = 255) -> 'Color.IColorAlpha': ...
        
        def rgba(self) -> 'Color.RGBA':
            return Color.RGBA.color(self.r, self.g, self.b, self.a)
        
        def argb(self) -> 'Color.ARGB':
            return Color.ARGB.color(self.r, self.g, self.b, self.a)
        
        def abgr(self) -> 'Color.ABGR':
            return Color.ABGR.color(self.r, self.g, self.b, self.a)
        
        def bgra(self) -> 'Color.BGRA':
            return Color.BGRA.color(self.r, self.g, self.b, self.a)
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self)
        
        def __str__(self) -> str:
            return format_hex(self, 8)
        
    class RGB(IColor):
        """
        RGB Representation of color.
        """
        
        @classmethod
        def length(cls) -> int:
            return 3
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> 'Color.RGB':
            return cls((r << 8 | g) << 8 | b)
        
        @property
        def r(self) -> int:
            return self.value >> 16 & 0xff
        
        @property
        def g(self) -> int:
            return self.value >> 8 & 0xff
        
        @property
        def b(self) -> int:
            return self.value & 0xff
        
        @r.setter
        @property_with_notify
        def r(self, r: int):
            self.value = (r << 8 | self.g) << 8 | self.b
        
        @g.setter
        @property_with_notify
        def g(self, g: int):
            self.value = (self.r << 8 | g) << 8 | self.b
        
        @b.setter
        @property_with_notify
        def b(self, b: int):
            self.value = (self.r << 8 | self.g) << 8 | b
        
        def __iter__(self):
            return iter((self.r, self.g, self.b))
        
        def rgb(self) -> 'Color.RGB':
            return self

    class RGBA(IColorAlpha):
        """
        RGBA Representation of alpha-channeled color.
        """
        
        @classmethod
        def length(cls) -> int:
            return 4
        
        @classmethod
        def color(cls, r: int, g: int, b: int, a: int = 255) -> 'Color.RGBA':
            return cls(((r << 8 | g) << 8 | b) << 8 | a)

        @property
        def r(self) -> int:
            return self.value >> 24 & 0xff
        
        @property
        def g(self) -> int:
            return self.value >> 16 & 0xff
        
        @property
        def b(self) -> int:
            return self.value >> 8 & 0xff
        
        @property
        def a(self) -> int: 
            return self.value & 0xff
        
        @r.setter
        @property_with_notify
        def r(self, r: int):
            self.value = ((r << 8 | self.g) << 8 | self.b) << 8 | self.a
        
        @g.setter
        @property_with_notify
        def g(self, g: int):
            self.value = ((self.r << 8 | g) << 8 | self.b) << 8 | self.a
        
        @b.setter
        @property_with_notify
        def b(self, b: int):
            self.value = ((self.r << 8 | self.g) << 8 | b) << 8 | self.a

        @a.setter
        @property_with_notify
        def a(self, a: int):
            self.value = ((self.r << 8 | self.g) << 8 | self.b) << 8 | a
        
        def __iter__(self):
            return iter((self.r, self.g, self.b, self.a))
        
        def rgba(self) -> 'Color.RGBA':
            return self
        
    class BGR(IColor):
        """
        BGR Representation of color.
        """
        
        @classmethod
        def length(cls) -> int:
            return 3
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> 'Color.BGR':
            return cls((b << 8 | g) << 8 | r)
        
        @property
        def b(self) -> int:
            return self.value >> 16 & 0xff
        
        @property
        def g(self) -> int:
            return self.value >> 8 & 0xff
        
        @property
        def r(self) -> int:
            return self.value & 0xff
        
        @b.setter
        @property_with_notify
        def b(self, b: int):
            self.value = (b << 8 | self.g) << 8 | self.r
        
        @g.setter
        @property_with_notify
        def g(self, g: int):
            self.value = (self.b << 8 | g) << 8 | self.r
        
        @r.setter
        @property_with_notify
        def r(self, r: int):
            self.value = (self.b << 8 | self.g) << 8 | r
        
        def __iter__(self):
            return iter((self.b, self.g, self.r))
        
        def bgr(self) -> 'Color.BGR':
            return self
        
    class BGRA(IColorAlpha):
        """
        BGRA Representation of alpha-channeled color.
        """
        
        @classmethod
        def length(cls) -> int:
            return 4
        
        @classmethod
        def color(cls, r: int, g: int, b: int, a: int = 255) -> 'Color.BGRA':
            return cls(((b << 8 | g) << 8 | r) << 8 | a)
        
        @property
        def b(self) -> int:
            return self.value >> 24 & 0xff
        
        @property
        def g(self) -> int:
            return self.value >> 16 & 0xff
        
        @property
        def r(self) -> int:
            return self.value >> 8 & 0xff
        
        @property
        def a(self) -> int:
            return self.value & 0xff
        
        @b.setter
        @property_with_notify
        def b(self, b: int):
            self.value = ((b << 8 | self.g) << 8 | self.r) << 8 | self.a
        
        @g.setter
        @property_with_notify
        def g(self, g: int):
            self.value = ((self.b << 8 | g) << 8 | self.r) << 8 | self.a
        
        @r.setter
        @property_with_notify
        def r(self, r: int):
            self.value = ((self.b << 8 | self.g) << 8 | r) << 8 | self.a

        @a.setter
        @property_with_notify
        def a(self, a: int):
            self.value = ((self.b << 8 | self.g) << 8 | self.r) << 8 | a
        
        def __iter__(self):
            return iter((self.b, self.g, self.r, self.a))
        
    class ARGB(IColorAlpha):
        """
        ARGB Representation of alpha-channeled color.
        """
        
        @classmethod
        def length(cls) -> int:
            return 4
        
        @classmethod
        def color(cls, r: int, g: int, b: int, a: int = 255) -> 'Color.ARGB':
            return cls(((a << 8 | r) << 8 | g) << 8 | b)
        
        @property
        def a(self) -> int:
            return self.value >> 24 & 0xff
        
        @property
        def r(self) -> int:
            return self.value >> 16 & 0xff
        
        @property
        def g(self) -> int:
            return self.value >> 8 & 0xff
        
        @property
        def b(self) -> int:
            return self.value & 0xff
        
        @a.setter
        @property_with_notify
        def a(self, a: int):
            self.value = ((a << 8 | self.r) << 8 | self.g) << 8 | self.b
            
        @r.setter
        @property_with_notify
        def r(self, r: int):
            self.value = ((self.a << 8 | r) << 8 | self.g) << 8 | self.b
        
        @g.setter
        @property_with_notify
        def g(self, g: int):
            self.value = ((self.a << 8 | self.r) << 8 | g) << 8 | self.b
        
        @b.setter
        @property_with_notify
        def b(self, b: int):
            self.value = ((self.a << 8 | self.r) << 8 | self.g) << 8 | b
        
        def __iter__(self):
            return iter((self.a, self.r, self.g, self.b))
        
        def argb(self) -> 'Color.ARGB':
            return self
        
    class ABGR(IColorAlpha):
        """
        ABGR Representation of alpha-channeled color.
        """
        
        @classmethod
        def length(cls) -> int:
            return 4
        
        @classmethod
        def color(cls, r: int, g: int, b: int, a: int = 255) -> 'Color.ABGR':
            return cls(((a << 8 | b) << 8 | g) << 8 | r)
        
        @property
        def a(self) -> int:
            return self.value >> 24 & 0xff
        
        @property
        def b(self) -> int:
            return self.value >> 16 & 0xff
        
        @property
        def g(self) -> int:
            return self.value >> 8 & 0xff
        
        @property
        def r(self) -> int:
            return self.value & 0xff
        
        @a.setter
        @property_with_notify
        def a(self, a: int):
            self.value = ((a << 8 | self.b) << 8 | self.g) << 8 | self.r
        
        @b.setter
        @property_with_notify
        def b(self, b: int):
            self.value = ((self.a << 8 | b) << 8 | self.g) << 8 | self.r
        
        @g.setter
        @property_with_notify
        def g(self, g: int):
            self.value = ((self.a << 8 | self.b) << 8 | g) << 8 | self.r
        
        @r.setter
        @property_with_notify
        def r(self, r: int):
            self.value = ((self.a << 8 | self.b) << 8 | self.g) << 8 | r
        
        def __iter__(self):
            return iter((self.a, self.b, self.g, self.r))
        
        def abgr(self) -> 'Color.ABGR':
            return self
        
    class HSL(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        HSL Representation of color.
        """
        
        _hue: float
        _saturation: float
        _luminance: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> 'Color.HSL':
            return Color.RGB.color(r, g, b).hsl()
        
        @classmethod
        def from_hsl(cls, h: float, s: float, l: float):
            return cls(h / 360, s / 100, l / 100)
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).hsl()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, hue: float = 0.0, saturation: float = 0.0, luminance: float = 0.0):
            self._hue = hue
            self._saturation = saturation
            self._luminance = luminance
        
        @property
        def hue(self) -> float:
            return self._hue
        
        @hue.setter
        @property_with_notify
        def hue(self, hue: float):
            self._hue = hue
        
        @property
        def saturation(self) -> float:
            return self._saturation
        
        @saturation.setter
        @property_with_notify
        def saturation(self, saturation: float):
            self._saturation = saturation
        
        @property
        def luminance(self) -> float:
            return self._luminance
        
        @luminance.setter
        @property_with_notify
        def luminance(self, luminance: float):
            self._luminance = luminance
        
        @property
        def h(self) -> int:
            return round(self._hue * 360.0)
        
        @h.setter
        def h(self, h: int):
            self.hue = h / 360.0
        
        @property
        def s(self) -> int:
            return round(self._saturation * 100)
        
        @s.setter
        def s(self, s: int):
            self.saturation = s / 100.0
        
        @property
        def l(self) -> int:
            return round(self._luminance * 100)
        
        @l.setter
        def l(self, l: int):
            self.luminance = l / 100.0
            
        def __iter__(self):
            return iter((self.h, self.s, self.l))
        
        def __str__(self):
            return f'({self.h} {self.s} {self.l})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            r = MathUtil.clamp(abs(self._hue * 6.0 - 3.0) - 1.0, 0.0, 1.0)
            g = MathUtil.clamp(2.0 - abs(self._hue * 6.0 - 2.0), 0.0, 1.0)
            b = MathUtil.clamp(2.0 - abs(self._hue * 6.0 - 4.0), 0.0, 1.0)
            c = (1.0 - abs(2.0 * self._luminance - 1.0)) * self._saturation
            r = (r - 0.5) * c + self._luminance
            g = (g - 0.5) * c + self._luminance
            b = (b - 0.5) * c + self._luminance
            return Color.RGB.color(round(r * 255), round(g * 255), round(b * 255))
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self
        
        def hsv(self) -> 'Color.HSV':
            v = self._luminance + self._saturation * min(self._luminance, 1 - self._luminance)
            if v == 0:
                s = 0.0
            else:
                s = 2 * (1 - self._luminance / v)
            return Color.HSV(self._hue, s, v)
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.rgb().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.rgb().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.rgb().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.rgb().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.rgb().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.rgb().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.rgb().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._hue, self._saturation, self._luminance)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.hsl()
            return self._hue == value._hue and self._saturation == value._saturation and self._luminance == value._luminance
    
    class GLColor(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        OpenGL format color representation.
        """
        value: 'Color.IColorAlpha'
        
        def __init__(self, value: 'Color.IColorAlpha'):
            self.value = value
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).gl()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        @property
        def r(self) -> float:
            return self.value.r / 255
        
        @r.setter
        @property_with_notify
        def r(self, r: float):
            self.value.r = int(r * 255)
        
        @property
        def g(self) -> float:
            return self.value.g / 255
        
        @g.setter
        @property_with_notify
        def g(self, g: float):
            self.value.g = int(g * 255)
        
        @property
        def b(self) -> float:
            return self.value.b / 255
        
        @b.setter
        @property_with_notify
        def b(self, b: float):
            self.value.b = int(b * 255)
        
        @property
        def a(self) -> float:
            return self.value.a / 255
        
        @a.setter
        @property_with_notify
        def a(self, a: float):
            self.value.a = int(a * 255)
            
        def rgb(self) -> 'Color.RGB':
            return self.value.rgb()
            
        def bgr(self) -> 'Color.BGR':
            return self.value.bgr()
            
        def rgba(self) -> 'Color.RGBA':
            return self.value.rgba()
            
        def argb(self) -> 'Color.ARGB':
            return self.value.argb()
            
        def abgr(self) -> 'Color.ABGR':
            return self.value.abgr()
            
        def bgra(self) -> 'Color.BGRA':
            return self.value.bgra()
        
        def hsl(self) -> 'Color.HSL':
            return self.value.hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.value.hsv()
        
        def gl(self) -> 'Color.GLColor':
            return self
        
        def xyz(self) -> 'Color.XYZ':
            return self.value.xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.value.cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.value.yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.value.lab()
        
        def luv(self) -> 'Color.LUV':
            return self.value.luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.value.lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.value.oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.value.oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.value.lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.value.hsi()
        
        def __eq__(self, color: 'Color.IColorConvertible') -> bool:
            return self.value == color.gl().value
        
        def copy(self) -> Self:
            return self.__class__(self.value)
        
    class HSV(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        HSV Representation of color.
        """
        
        _hue: float
        _saturation: float
        _value: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> 'Color.HSV':
            return Color.RGB.color(r, g, b).hsv()
        
        @classmethod
        def from_hsv(cls, h: float, s: float, v: float):
            return cls(h / 360, s / 100, v / 100)
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).hsv()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, hue: float = 0.0, saturation: float = 0.0, value: float = 0.0):
            self._hue = hue
            self._saturation = saturation
            self._value = value
        
        @property
        def hue(self) -> float:
            return self._hue
        
        @hue.setter
        @property_with_notify
        def hue(self, hue: float):
            self._hue = hue
        
        @property
        def saturation(self) -> float:
            return self._saturation
        
        @saturation.setter
        @property_with_notify
        def saturation(self, saturation: float):
            self._saturation = saturation
        
        @property
        def value(self) -> float:
            return self._value
        
        @value.setter
        @property_with_notify
        def value(self, value: float):
            self._value = value
            
        @property
        def h(self) -> int:
            return round(self._hue * 360.0)
        
        @h.setter
        def h(self, h: int):
            self.hue = h / 360.0
        
        @property
        def s(self) -> int:
            return round(self._saturation * 100)
        
        @s.setter
        def s(self, s: int):
            self.saturation = s / 100.0
        
        @property
        def v(self) -> int:
            return round(self._value * 100)
        
        @v.setter
        def v(self, v: int):
            self.value = v / 100.0
            
        def __iter__(self):
            return iter((self.h, self.s, self.v))
        
        def __str__(self):
            return f'({self.h} {self.s} {self.v})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            r = MathUtil.clamp(abs(self._hue * 6.0 - 3.0) - 1.0, 0.0, 1.0)
            g = MathUtil.clamp(2.0 - abs(self._hue * 6.0 - 2.0), 0.0, 1.0)
            b = MathUtil.clamp(2.0 - abs(self._hue * 6.0 - 4.0), 0.0, 1.0)
            r = (r * self._saturation + 1.0 - self._saturation) * self._value
            g = (g * self._saturation + 1.0 - self._saturation) * self._value
            b = (b * self._saturation + 1.0 - self._saturation) * self._value
            return Color.RGB.color(round(r * 255), round(g * 255), round(b * 255))
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            l = self._value * (1 - self._saturation / 2)
            if l == 0 or l == 1:
                s = 0.0
            else:
                s = (self._value - l) / min(l, 1 - l)
            return Color.HSL(self._hue, s, l)
        
        def hsv(self) -> 'Color.HSV':
            return self
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.rgb().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.rgb().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.rgb().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.rgb().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.rgb().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.rgb().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.rgb().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._hue, self._saturation, self._value)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.hsv()
            return self._hue == value._hue and self._saturation == value._saturation and self._value == value._value
        
    class XYZ(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        CIE XYZ Representation of color.
        """
        
        _x: float
        _y: float
        _z: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).xyz()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).xyz()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, x: float = 0.0, y: float = 0.0, z: float = 0.0):
            self._x = x
            self._y = y
            self._z = z
        
        @property
        def x(self) -> float:
            return self._x
        
        @x.setter
        @property_with_notify
        def x(self, x: float):
            self._x = x
        
        @property
        def y(self) -> float:
            return self._y
        
        @y.setter
        @property_with_notify
        def y(self, y: float):
            self._y = y
        
        @property
        def z(self) -> float:
            return self._z
        
        @z.setter
        @property_with_notify
        def z(self, z: float):
            self._z = z
            
        def __iter__(self):
            return iter((self._x, self._y, self._z))
        
        def __str__(self):
            return f'({self._x} {self._y} {self._z})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            r = 3.2404542 * self._x - 1.5371385 * self._y - 0.4985314 * self._z
            g = -0.9692660 * self._x + 1.8760108 * self._y + 0.0415560 * self._z
            b = 0.0556434 * self._x - 0.2040259 * self._y + 1.0572252 * self._z
            l = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
            if l <= 0.0: r = g = b = 0.0
            elif l >= 1.0: r = g = b = 1.0
            else:
                t = 1.0
                for c in (r, g, b):
                    if c < 0.0:
                        t = min(t, l / (l - c))
                    elif c > 1.0:
                        t = min(t, (1.0 - l) / (c - l))
                r = l + t * (r - l)
                g = l + t * (g - l)
                b = l + t * (b - l)
            r, g, b = map(lambda v: 12.92 * v if v <= 0.0031308 else 1.055 * (v ** (1/2.4)) - 0.055, (r, g, b))
            return Color.RGB.color(round(r * 255), round(g * 255), round(b * 255))
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            x = self._x / 0.95047
            y = self._y / 1.00000
            z = self._z / 1.08883
            epsilon = 216 / 24389
            kappa = 24389 / 27
            x, y, z = map(lambda t: t ** (1 / 3) if t > epsilon else (kappa * t + 16) / 116, (x, y, z))
            l = 116 * y - 16
            a = 500 * (x - y)
            b = 200 * (y - z)
            return Color.LAB(l, a, b)
        
        def luv(self) -> 'Color.LUV':
            kappa = 24389 / 27
            epsilon = 216 / 24389
            x_n = 0.95047; y_n = 1.00000; z_n = 1.08883
            l = 116 * ((self._y / y_n) ** (1 / 3)) - 16 if (self._y / y_n) > epsilon else kappa * (self._y / 1.00000)
            u_ = (4 * self._x) / (self._x + 15 * self._y + 3 * self._z)
            v_ = (9 * self._y) / (self._x + 15 * self._y + 3 * self._z)
            u_n = (4 * x_n) / (x_n + 15 * y_n + 3 * z_n)
            v_n = (9 * y_n) / (x_n + 15 * y_n + 3 * z_n)
            u = 13 * l * (u_ - u_n)
            v = 13 * l * (v_ - v_n)
            return Color.LUV(l, u, v)
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.luv().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            l = 0.8189330101 * self._x + 0.3618667424 * self._y - 0.1288597137 * self._z
            m = 0.0329845436 * self._x + 0.9293118715 * self._y + 0.0361456387 * self._z
            s = 0.0482003018 * self._x + 0.2643662691 * self._y + 0.6338517070 * self._z
            l_ = math.cbrt(l); m_ = math.cbrt(m); s_ = math.cbrt(s)
            l = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
            a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
            b = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
            return Color.OKLAB(l, a, b)
        
        def oklch(self) -> 'Color.OKLCH':
            return self.oklab().oklch()
        
        def lms(self) -> 'Color.LMS':
            l = 0.7328 * self._x + 0.4296 * self._y - 0.1624 * self._z
            m = -0.7036 * self._x + 1.6975 * self._y + 0.0061 * self._z
            s = 0.0030 * self._x + 0.0136 * self._y + 0.9834 * self._z
            return Color.LMS(l, m, s)
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._x, self._y, self._z)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.xyz()
            return self._x == value._x and self._y == value._y and self._z == value._z
    
    class CMYK(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        CMYK Representation of color.
        """
        
        _c: int
        _m: int
        _y: int
        _k: int
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).cmyk()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).cmyk()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, cyan: int = 0, magenta: int = 0, yellow: int = 0, key: int = 0):
            self._c = cyan
            self._m = magenta
            self._y = yellow
            self._k = key
        
        @property
        def c(self) -> int:
            return self._c
        
        @c.setter
        @property_with_notify
        def c(self, c: int):
            self._c = c
            
        @property
        def m(self) -> int:
            return self._m
        
        @m.setter
        @property_with_notify
        def m(self, m: int):
            self._m = m
        
        @property
        def y(self) -> int:
            return self._y
        
        @y.setter
        @property_with_notify
        def y(self, y: int):
            self._y = y
        
        @property
        def k(self) -> int:
            return self._k
        
        @k.setter
        @property_with_notify
        def k(self, k: int):
            self._k = k
            
        def __iter__(self):
            return iter((self.c, self.m, self.y, self.k))
        
        def __str__(self):
            return f'({self.c}% {self.m}% {self.y}% {self.k}%)'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            c, m, y, k = map(lambda x: x / 100, (self.c, self.m, self.y, self.k))
            r = round(255 * (1 - c) * (1 - k))
            g = round(255 * (1 - m) * (1 - k))
            b = round(255 * (1 - y) * (1 - k))
            return Color.RGB.color(r, g, b)
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.rgb().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.rgb().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.rgb().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.rgb().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.rgb().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.rgb().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.rgb().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._c, self._m, self._y, self._k)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.cmyk()
            return self._c == value._c and self._m == value._m and self._y == value._y and self._k == value._k

    class YUV(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        YUV Representation of color.
        """
        
        _y: int
        _u: int
        _v: int
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).yuv()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).yuv()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, y: int = 0, u: int = 0, v: int = 0):
            self._y = y
            self._u = u
            self._v = v
        
        @property
        def y(self) -> int:
            return self._y
        
        @y.setter
        @property_with_notify
        def y(self, y: int):
            self._y = y
        
        @property
        def u(self) -> int:
            return self._u
        
        @u.setter
        @property_with_notify
        def u(self, u: int):
            self._u = u
        
        @property
        def v(self) -> int:
            return self._v
        
        @v.setter
        @property_with_notify
        def v(self, v: int):
            self._v = v
            
        def __iter__(self):
            return iter((self.y, self.u, self.v))
        
        def __str__(self):
            return f'({self.y} {self.u} {self.v})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            y, u, v = map(lambda x: x / 255, (self.y, self.u, self.v))
            r = y + 1.13983 * v
            g = y - 0.39465 * u - 0.58060 * v
            b = y + 2.03211 * u
            return Color.RGB.color(round(255 * r), round(255 * g), round(255 * b))
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.rgb().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self
        
        def lab(self) -> 'Color.LAB':
            return self.rgb().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.rgb().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.rgb().lchuv()
        
        def oklab(self) -> 'Color.LAB':
            return self.rgb().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.rgb().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.rgb().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._y, self._u, self._v)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.yuv()
            return self._y == value._y and self._u == value._u and self._v == value._v

    class LAB(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        CIE LAB Representation of color.
        """
        
        _l: float
        _a: float
        _b: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).lab()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).lab()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, l: float = 0.0, a: float = 0.0, b: float = 0.0):
            self._l = l
            self._a = a
            self._b = b
        
        @property
        def l(self) -> float:
            return self._l
        
        @l.setter
        @property_with_notify
        def l(self, l: float):
            self._l = l
        
        @property
        def a(self) -> float:
            return self._a
        
        @a.setter
        @property_with_notify
        def a(self, a: float):
            self._a = a
        
        @property
        def b(self) -> float:
            return self._b
        
        @b.setter
        @property_with_notify
        def b(self, b: float):
            self._b = b
            
        def __iter__(self):
            return iter((self._l, self._a, self._b))
        
        def __str__(self):
            return f'({self._l} {self._a} {self._b})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            return self.xyz().rgb()
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            y = (self._l + 16) / 116
            x = self._a / 500 + y
            z = y - self._b / 200
            delta = 6 / 29
            x, y, z = map(lambda f: f ** 3 if f > delta else (3 * (delta ** 2)) * (f - 16 / 116), (x, y, z))
            x = 0.95047 * x
            y = 1.00000 * y
            z = 1.08883 * z
            return Color.XYZ(x, y, z)
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self
        
        def luv(self) -> 'Color.LUV':
            return self.xyz().luv()
        
        def oklab(self) -> 'Color.LAB':
            return self.xyz().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.oklab().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.xyz().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._l, self._a, self._b)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.lab()
            return self._l == value._l and self._a == value._a and self._b == value._b

    class LUV(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        CIE LUV Representation of color.
        """
        
        _l: float
        _u: float
        _v: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).luv()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).luv()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, l: float = 0.0, u: float = 0.0, v: float = 0.0):
            self._l = l
            self._u = u
            self._v = v
        
        @property
        def l(self) -> float:
            return self._l
        
        @l.setter
        @property_with_notify
        def l(self, l: float):
            self._l = l
        
        @property
        def u(self) -> float:
            return self._u
        
        @u.setter
        @property_with_notify
        def u(self, u: float):
            self._u = u
        
        @property
        def v(self) -> float:
            return self._v
        
        @v.setter
        @property_with_notify
        def v(self, v: float):
            self._v = v
            
        def __iter__(self):
            return iter((self._l, self._u, self._v))
        
        def __str__(self):
            return f'({self._l} {self._u} {self._v})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            return self.xyz().rgb()
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            if self._l == 0.0:
                return Color.XYZ(0.0, 0.0, 0.0)
            kappa = 24389 / 27
            epsilon = 216 / 24389
            x_n = 0.95047; y_n = 1.00000; z_n = 1.08883
            y = y_n * (((self._l + 16) / 116) ** 3) if self._l > (kappa * epsilon) else y_n * (self._l / kappa)
            u_n = (4 * x_n) / (x_n + 15 * y_n + 3 * z_n)
            v_n = (9 * y_n) / (x_n + 15 * y_n + 3 * z_n)
            u_ = (self._u / (13 * self._l)) + u_n
            v_ = (self._v / (13 * self._l)) + v_n
            x = y * ((9 * u_) / (4 * v_))
            z = y * ((12 - 3 * u_ - 20 * v_) / (4 * v_))
            return Color.XYZ(x, y, z)
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.xyz().lab()
        
        def luv(self) -> 'Color.LUV':
            return self
        
        def lchuv(self) -> 'Color.LCHUV':
            c = ((self._u ** 2) + (self._v ** 2)) ** 0.5
            h = math.atan2(self._v, self._u) * (180 / math.pi)
            if h < 0:
                h += 360
            return Color.LCHUV(self._l, c, h)
        
        def oklab(self) -> 'Color.LAB':
            return self.xyz().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.oklab().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.xyz().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._l, self._u, self._v)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.luv()
            return self._l == value._l and self._u == value._u and self._v == value._v

    class LCHUV(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        CIE LCHUV Representation of color.
        """
        
        _l: float
        _c: float
        _h: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).lchuv()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).lchuv()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, l: float = 0.0, c: float = 0.0, h: float = 0.0):
            self._l = l
            self._c = c
            self._h = h
        
        @property
        def l(self) -> float:
            return self._l
        
        @l.setter
        @property_with_notify
        def l(self, l: float):
            self._l = l
        
        @property
        def c(self) -> float:
            return self._c
        
        @c.setter
        @property_with_notify
        def c(self, c: float):
            self._c = c
        
        @property
        def h(self) -> float:
            return self._h
        
        @h.setter
        @property_with_notify
        def h(self, h: float):
            self._h = h
            
        def __iter__(self):
            return iter((self._l, self._c, self._h))
        
        def __str__(self):
            return f'({self._l} {self._c} {self._h})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            return self.xyz().rgb()
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.luv().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.xyz().lab()
        
        def luv(self) -> 'Color.LUV':
            h = self._h * (math.pi / 180)
            u = self._c * math.cos(h)
            v = self._c * math.sin(h)
            return Color.LUV(self._l, u, v)
        
        def lchuv(self) -> 'Color.LCHUV':
            return self
        
        def oklab(self) -> 'Color.LAB':
            return self.xyz().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.oklab().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.xyz().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._l, self._c, self._h)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.luv()
            return self._l == value._l and self._c == value._c and self._h == value._h

    class LMS(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        LMS Representation of color.
        """
        
        _l: float
        _m: float
        _s: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).lms()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).lms()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, l: float = 0.0, m: float = 0.0, s: float = 0.0):
            self._l = l
            self._m = m
            self._s = s
        
        @property
        def l(self) -> float:
            return self._l
        
        @l.setter
        @property_with_notify
        def l(self, l: float):
            self._l = l
        
        @property
        def m(self) -> float:
            return self._m
        
        @m.setter
        @property_with_notify
        def m(self, m: float):
            self._m = m
        
        @property
        def s(self) -> float:
            return self._s
        
        @s.setter
        @property_with_notify
        def s(self, s: float):
            self._s = s
            
        def __iter__(self):
            return iter((self._l, self._m, self._s))
        
        def __str__(self):
            return f'({self._l} {self._m} {self._s})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            return self.xyz().rgb()
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            x = 1.096124 * self._l - 0.278869 * self._m + 0.182745 * self._s
            y = 0.454369 * self._l + 0.473533 * self._m + 0.072098 * self._s
            z = -0.009628 * self._l - 0.005698 * self._m + 1.015326 * self._s
            return Color.XYZ(x, y, z)
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.xyz().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.xyz().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.luv().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.xyz().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.oklab().oklch()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._l, self._m, self._s)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.lms()
            return self._l == value._l and self._m == value._m and self._s == value._s

    class OKLAB(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        Oklab Representation of color.
        """
        
        _l: float
        _a: float
        _b: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).oklab()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).oklab()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, l: float = 0.0, a: float = 0.0, b: float = 0.0):
            self._l = l
            self._a = a
            self._b = b
        
        @property
        def l(self) -> float:
            return self._l
        
        @l.setter
        @property_with_notify
        def l(self, l: float):
            self._l = l
        
        @property
        def a(self) -> float:
            return self._a
        
        @a.setter
        @property_with_notify
        def a(self, a: float):
            self._a = a
        
        @property
        def b(self) -> float:
            return self._b
        
        @b.setter
        @property_with_notify
        def b(self, b: float):
            self._b = b
            
        def __iter__(self):
            return iter((self._l, self._a, self._b))
        
        def __str__(self):
            return f'({self._l} {self._a} {self._b})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            return self.xyz().rgb()
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            l_ = 1.0000000000 * self._l + 0.3963377774 * self._a + 0.2158037573 * self._b
            m_ = 1.0000000000 * self._l - 0.1055613458 * self._a - 0.0638541728 * self._b
            s_ = 1.0000000000 * self._l - 0.0894841775 * self._a - 1.2914855480 * self._b
            l = l_ ** 3; m = m_ ** 3; s = s_ ** 3
            x = 1.2270138511 * l - 0.5577999807 * m + 0.2812561490 * s
            y = -0.0405801784 * l + 1.1122568696 * m - 0.0716766787 * s
            z = -0.0763812845 * l - 0.4214819784 * m + 1.5861632204 * s
            return Color.XYZ(x, y, z)
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.xyz().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.xyz().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.luv().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self
        
        def oklch(self) -> 'Color.OKLCH':
            c = ((self._a ** 2) + (self._b ** 2)) ** 0.5
            h = math.atan2(self._b, self._a) * (180 / math.pi)
            if h < 0:
                h += 360
            return Color.OKLCH(self._l, c, h)
        
        def lms(self) -> 'Color.LMS':
            return self.xyz().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._l, self._a, self._b)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.lab()
            return self._l == value._l and self._a == value._a and self._b == value._b

    class OKLCH(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        OKLCH Representation of color.
        """
        
        _l: float
        _c: float
        _h: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).oklch()
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).lab()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, l: float = 0.0, c: float = 0.0, h: float = 0.0):
            self._l = l
            self._c = c
            self._h = h
        
        @property
        def l(self) -> float:
            return self._l
        
        @l.setter
        @property_with_notify
        def l(self, l: float):
            self._l = l
        
        @property
        def c(self) -> float:
            return self._c
        
        @c.setter
        @property_with_notify
        def c(self, c: float):
            self._c = c
        
        @property
        def h(self) -> float:
            return self._h
        
        @h.setter
        @property_with_notify
        def h(self, h: float):
            self._h = h
            
        def __iter__(self):
            return iter((self._l, self._c, self._h))
        
        def __str__(self):
            return f'({self._l} {self._c} {self._h})'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            return self.xyz().rgb()
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.oklab().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.xyz().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.xyz().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.luv().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            h = self._h * (math.pi / 180)
            a = self._c * math.cos(h)
            b = self._c * math.sin(h)
            return Color.OKLAB(self._l, a, b)
        
        def oklch(self) -> 'Color.OKLCH':
            return self
        
        def lms(self) -> 'Color.LMS':
            return self.xyz().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self.rgb().hsi()
        
        def copy(self) -> Self:
            return self.__class__(self._l, self._c, self._h)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.oklch()
            return self._l == value._l and self._c == value._c and self._h == value._h

    class HSI(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        HSI Representation of color.
        """
        
        _hue: float
        _saturation: float
        _intensity: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).hsi()
        
        @classmethod
        def from_hsi(cls, h: int, s: int, i: int) -> Self:
            return Color.HSI(h / 360.0, s / 100.0, i / 100.0)
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).hsi()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, hue: float = 0.0, saturation: float = 0.0, intensity: float = 0.0):
            self._hue = hue
            self._saturation = saturation
            self._intensity = intensity
        
        @property
        def hue(self) -> float:
            return self._hue
        
        @hue.setter
        @property_with_notify
        def hue(self, hue: float):
            self._hue = hue
        
        @property
        def saturation(self) -> float:
            return self._saturation
        
        @saturation.setter
        @property_with_notify
        def saturation(self, saturation: float):
            self._saturation = saturation
        
        @property
        def intensity(self) -> float:
            return self._intensity
        
        @intensity.setter
        @property_with_notify
        def intensity(self, intensity: float):
            self._intensity = intensity
            
        @property
        def h(self) -> int:
            return round(self._hue * 360.0)
        
        @h.setter
        def h(self, h: int):
            self.hue = h / 360.0
            
        @property
        def s(self) -> int:
            return round(self._saturation * 100.0)
        
        @s.setter
        def s(self, s: int):
            self.saturation = s / 100.0
            
        @property
        def i(self) -> int:
            return round(self._intensity * 100.0)
        
        @i.setter
        def i(self, i: int):
            self.intensity = i / 100.0
            
        def __iter__(self):
            return iter((self.h, self.s, self.i))
        
        def __str__(self):
            return f'({self.h} {self.s}% {self.i}%)'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            h = self._hue * (math.pi / 180)
            if 0.0 <= h < ((2/3) * math.pi):
                b = self._intensity * (1 - self._saturation)
                r = self._intensity * (1 + ((self._saturation * math.cos(h)) / math.cos((1/3) * math.pi - h)))
                g = 3 * self._intensity - (r + b)
            elif ((2/3) * math.pi) <= h < ((4/3) * math.pi):
                h = h - (2/3) * math.pi
                r = self._intensity * (1 - self._saturation)
                g = self._intensity * (1 + ((self._saturation * math.cos(h)) / math.cos((1/3) * math.pi - h)))
                b = 3 * self._intensity - (r + g)
            elif ((4/3) * math.pi) <= h < (2 * math.pi):
                h = h - (4/3) * math.pi
                g = self._intensity * (1 - self._saturation)
                b = self._intensity * (1 + ((self._saturation * math.cos(h)) / math.cos((1/3) * math.pi - h)))
                r = 3 * self._intensity - (g + b)
            return Color.RGB.color(round(r * 255), round(g * 255), round(b * 255))
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.rgb().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.rgb().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.rgb().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.rgb().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.rgb().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.rgb().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.rgb().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self
        
        def copy(self) -> Self:
            return self.__class__(self._hue, self._saturation, self._intensity)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.hsi()
            return self._hue == value._hue and self._saturation == value._saturation and self._intensity == value._intensity

    class LinearSRGB(IIdentifiableByColorTable, IPropertyChangedNotifySink, IHasInit):
        """
        Linear sRGB Representation of color.
        """
        
        _hue: float
        _saturation: float
        _intensity: float
        
        @classmethod
        def color(cls, r: int, g: int, b: int) -> Self:
            return Color.RGB.color(r, g, b).hsi()
        
        @classmethod
        def from_hsi(cls, h: int, s: int, i: int) -> Self:
            return Color.HSI(h / 360.0, s / 100.0, i / 100.0)
        
        @classmethod
        def from_id(cls, id: int, table: type['Color.IColorTable'] | None = None) -> Self:
            if table is None:
                table = Color.Table
            color = table._color_(table.ensure()[id]).hsi()
            if isinstance(color, Color.IIdentifiableByColorTable):
                color.table = table
                color.id = id
            return color
        
        def __init__(self, hue: float = 0.0, saturation: float = 0.0, intensity: float = 0.0):
            self._hue = hue
            self._saturation = saturation
            self._intensity = intensity
        
        @property
        def hue(self) -> float:
            return self._hue
        
        @hue.setter
        @property_with_notify
        def hue(self, hue: float):
            self._hue = hue
        
        @property
        def saturation(self) -> float:
            return self._saturation
        
        @saturation.setter
        @property_with_notify
        def saturation(self, saturation: float):
            self._saturation = saturation
        
        @property
        def intensity(self) -> float:
            return self._intensity
        
        @intensity.setter
        @property_with_notify
        def intensity(self, intensity: float):
            self._intensity = intensity
            
        @property
        def h(self) -> int:
            return round(self._hue * 360.0)
        
        @h.setter
        def h(self, h: int):
            self.hue = h / 360.0
            
        @property
        def s(self) -> int:
            return round(self._saturation * 100.0)
        
        @s.setter
        def s(self, s: int):
            self.saturation = s / 100.0
            
        @property
        def i(self) -> int:
            return round(self._intensity * 100.0)
        
        @i.setter
        def i(self, i: int):
            self.intensity = i / 100.0
            
        def __iter__(self):
            return iter((self.h, self.s, self.i))
        
        def __str__(self):
            return f'({self.h} {self.s}% {self.i}%)'
            
        def __repr__(self):
            return str(self)

        def rgb(self) -> 'Color.RGB':
            h = self._hue * (math.pi / 180)
            if 0.0 <= h < ((2/3) * math.pi):
                b = self._intensity * (1 - self._saturation)
                r = self._intensity * (1 + ((self._saturation * math.cos(h)) / math.cos((1/3) * math.pi - h)))
                g = 3 * self._intensity - (r + b)
            elif ((2/3) * math.pi) <= h < ((4/3) * math.pi):
                h = h - (2/3) * math.pi
                r = self._intensity * (1 - self._saturation)
                g = self._intensity * (1 + ((self._saturation * math.cos(h)) / math.cos((1/3) * math.pi - h)))
                b = 3 * self._intensity - (r + g)
            elif ((4/3) * math.pi) <= h < (2 * math.pi):
                h = h - (4/3) * math.pi
                g = self._intensity * (1 - self._saturation)
                b = self._intensity * (1 + ((self._saturation * math.cos(h)) / math.cos((1/3) * math.pi - h)))
                r = 3 * self._intensity - (g + b)
            return Color.RGB.color(round(r * 255), round(g * 255), round(b * 255))
        
        def rgba(self) -> 'Color.RGBA':
            return self.rgb().rgba()
        
        def bgr(self) -> 'Color.BGR':
            return self.rgb().bgr()
        
        def bgra(self) -> 'Color.BGRA':
            return self.rgb().bgra()
        
        def argb(self) -> 'Color.ARGB':
            return self.rgb().argb()
        
        def abgr(self) -> 'Color.ABGR':
            return self.rgb().abgr()
        
        def hsl(self) -> 'Color.HSL':
            return self.rgb().hsl()
        
        def hsv(self) -> 'Color.HSV':
            return self.rgb().hsv()
        
        def gl(self) -> 'Color.GLColor':
            return Color.GLColor(self.rgba())
        
        def xyz(self) -> 'Color.XYZ':
            return self.rgb().xyz()
        
        def cmyk(self) -> 'Color.CMYK':
            return self.rgb().cmyk()
        
        def yuv(self) -> 'Color.YUV':
            return self.rgb().yuv()
        
        def lab(self) -> 'Color.LAB':
            return self.rgb().lab()
        
        def luv(self) -> 'Color.LUV':
            return self.rgb().luv()
        
        def lchuv(self) -> 'Color.LCHUV':
            return self.rgb().lchuv()
        
        def oklab(self) -> 'Color.OKLAB':
            return self.rgb().oklab()
        
        def oklch(self) -> 'Color.OKLCH':
            return self.rgb().oklch()
        
        def lms(self) -> 'Color.LMS':
            return self.rgb().lms()
        
        def hsi(self) -> 'Color.HSI':
            return self
        
        def copy(self) -> Self:
            return self.__class__(self._hue, self._saturation, self._intensity)
        
        def __eq__(self, value: 'Color.IConvertibleColor'):
            value = value.hsi()
            return self._hue == value._hue and self._saturation == value._saturation and self._intensity == value._intensity

    class ID:
        ActiveBorder = 1
        ActiveCaption = 2
        ActiveCaptionText = 3
        AppWorkspace = 4
        Control = 5
        ControlDark = 6
        ControlDarkDark = 7
        ControlLight = 8
        ControlLightLight = 9
        ControlText = 10
        Desktop = 11
        GrayText = 12
        Highlight = 13
        HighlightText = 14
        HotTrack = 15
        InactiveBorder = 16
        InactiveCaption = 17
        InactiveCaptionText = 18
        Info = 19
        InfoText = 20
        Menu = 21
        MenuText = 22
        ScrollBar = 23
        Window = 24
        WindowFrame = 25
        WindowText = 26
        Transparent = 27
        AliceBlue = 28
        AntiqueWhite = 29
        Aqua = 30
        Aquamarine = 31
        Azure = 32
        Beige = 33
        Bisque = 34
        Black = 35
        BlanchedAlmond = 36
        Blue = 37
        BlueViolet = 38
        Brown = 39
        BurlyWood = 40
        CadetBlue = 41
        Chartreuse = 42
        Chocolate = 43
        Coral = 44
        CornflowerBlue = 45
        Cornsilk = 46
        Crimson = 47
        Cyan = 48
        DarkBlue = 49
        DarkCyan = 50
        DarkGoldenrod = 51
        DarkGray = 52
        DarkGreen = 53
        DarkKhaki = 54
        DarkMagenta = 55
        DarkOliveGreen = 56
        DarkOrange = 57
        DarkOrchid = 58
        DarkRed = 59
        DarkSalmon = 60
        DarkSeaGreen = 61
        DarkSlateBlue = 62
        DarkSlateGray = 63
        DarkTurquoise = 64
        DarkViolet = 65
        DeepPink = 66
        DeepSkyBlue = 67
        DimGray = 68
        DodgerBlue = 69
        Firebrick = 70
        FloralWhite = 71
        ForestGreen = 72
        Fuchsia = 73
        Gainsboro = 74
        GhostWhite = 75
        Gold = 76
        Goldenrod = 77
        Gray = 78
        Green = 79
        GreenYellow = 80
        Honeydew = 81
        HotPink = 82
        IndianRed = 83
        Indigo = 84
        Ivory = 85
        Khaki = 86
        Lavender = 87
        LavenderBlush = 88
        LawnGreen = 89
        LemonChiffon = 90
        LightBlue = 91
        LightCoral = 92
        LightCyan = 93
        LightGoldenrodYellow = 94
        LightGray = 95
        LightGreen = 96
        LightPink = 97
        LightSalmon = 98
        LightSeaGreen = 99
        LightSkyBlue = 100
        LightSlateGray = 101
        LightSteelBlue = 102
        LightYellow = 103
        Lime = 104
        LimeGreen = 105
        Linen = 106
        Magenta = 107
        Maroon = 108
        MediumAquamarine = 109
        MediumBlue = 110
        MediumOrchid = 111
        MediumPurple = 112
        MediumSeaGreen = 113
        MediumSlateBlue = 114
        MediumSpringGreen = 115
        MediumTurquoise = 116
        MediumVioletRed = 117
        MidnightBlue = 118
        MintCream = 119
        MistyRose = 120
        Moccasin = 121
        NavajoWhite = 122
        Navy = 123
        OldLace = 124
        Olive = 125
        OliveDrab = 126
        Orange = 127
        OrangeRed = 128
        Orchid = 129
        PaleGoldenrod = 130
        PaleGreen = 131
        PaleTurquoise = 132
        PaleVioletRed = 133
        PapayaWhip = 134
        PeachPuff = 135
        Peru = 136
        Pink = 137
        Plum = 138
        PowderBlue = 139
        Purple = 140
        Red = 141
        RosyBrown = 142
        RoyalBlue = 143
        SaddleBrown = 144
        Salmon = 145
        SandyBrown = 146
        SeaGreen = 147
        SeaShell = 148
        Sienna = 149
        Silver = 150
        SkyBlue = 151
        SlateBlue = 152
        SlateGray = 153
        Snow = 154
        SpringGreen = 155
        SteelBlue = 156
        Tan = 157
        Teal = 158
        Thistle = 159
        Tomato = 160
        Turquoise = 161
        Violet = 162
        Wheat = 163
        White = 164
        WhiteSmoke = 165
        Yellow = 166
        YellowGreen = 167
        ButtonFace = 168
        ButtonHighlight = 169
        ButtonShadow = 170
        GradientActiveCaption = 171
        GradientInactiveCaption = 172
        MenuBar = 173
        MenuHighlight = 174
    
    class IColorTable:
        _color_: type['Color.IConvertibleColor']
        
        @classmethod
        def ensure(cls) -> list[int]:
            """
            Get the color table list.
            """
    
    class Table(IColorTable):
        array: ClassVar[list[int] | None] = None
        
        @classmethod
        def ensure(cls) -> list[int]:
            if cls.array is None:
                cls.array = array = [0] * 175
                array[1] = int(Color.system(COLOR_ACTIVEBORDER).argb())
                array[2] = int(Color.system(COLOR_ACTIVECAPTION).argb())
                array[3] = int(Color.system(COLOR_CAPTIONTEXT).argb())
                array[4] = int(Color.system(COLOR_APPWORKSPACE).argb())
                array[168] = int(Color.system(COLOR_BTNFACE).argb())
                array[169] = int(Color.system(COLOR_BTNHILIGHT).argb())
                array[170] = int(Color.system(COLOR_BTNSHADOW).argb())
                array[5] = int(Color.system(COLOR_BTNFACE).argb())
                array[6] = int(Color.system(COLOR_BTNHILIGHT).argb())
                array[7] = int(Color.system(COLOR_3DDKSHADOW).argb())
                array[8] = int(Color.system(COLOR_3DLIGHT).argb())
                array[9] = int(Color.system(COLOR_BTNHILIGHT).argb())
                array[10] = int(Color.system(COLOR_BTNTEXT).argb())
                array[11] = int(Color.system(COLOR_BACKGROUND).argb())
                array[171] = int(Color.system(COLOR_GRADIENTACTIVECAPTION).argb())
                array[172] = int(Color.system(COLOR_GRADIENTINACTIVECAPTION).argb())
                array[12] = int(Color.system(COLOR_GRAYTEXT).argb())
                array[13] = int(Color.system(COLOR_HIGHLIGHT).argb())
                array[14] = int(Color.system(COLOR_HIGHLIGHTTEXT).argb())
                array[15] = int(Color.system(COLOR_HOTLIGHT).argb())
                array[16] = int(Color.system(COLOR_INACTIVEBORDER).argb())
                array[17] = int(Color.system(COLOR_INACTIVECAPTION).argb())
                array[18] = int(Color.system(COLOR_INACTIVECAPTIONTEXT).argb())
                array[19] = int(Color.system(COLOR_INFOBK).argb())
                array[20] = int(Color.system(COLOR_INFOTEXT).argb())
                array[21] = int(Color.system(COLOR_MENU).argb())
                array[173] = int(Color.system(COLOR_MENUBAR).argb())
                array[174] = int(Color.system(COLOR_MENUHILIGHT).argb())
                array[22] = int(Color.system(COLOR_MENUTEXT).argb())
                array[23] = int(Color.system(COLOR_SCROLLBAR).argb())
                array[24] = int(Color.system(COLOR_WINDOW).argb())
                array[25] = int(Color.system(COLOR_WINDOWFRAME).argb())
                array[26] = int(Color.system(COLOR_WINDOWTEXT).argb())
                array[27] = 16777215
                array[28] = -984833
                array[29] = -332841
                array[30] = -16711681
                array[31] = -8388652
                array[32] = -983041
                array[33] = -657956
                array[34] = -6972
                array[35] = -16777216
                array[36] = -5171
                array[37] = -16776961
                array[38] = -7722014
                array[39] = -5952982
                array[40] = -2180985
                array[41] = -10510688
                array[42] = -8388864
                array[43] = -2987746
                array[44] = -32944
                array[45] = -10185235
                array[46] = -1828
                array[47] = -2354116
                array[48] = -16711681
                array[49] = -16777077
                array[50] = -16741493
                array[51] = -4684277
                array[52] = -5658199
                array[53] = -16751616
                array[54] = -4343957
                array[55] = -7667573
                array[56] = -11179217
                array[57] = -29696
                array[58] = -6737204
                array[59] = -7667712
                array[60] = -1468806
                array[61] = -7357301
                array[62] = -12042869
                array[63] = -13676721
                array[64] = -16724271
                array[65] = -7077677
                array[66] = -60269
                array[67] = -16728065
                array[68] = -9868951
                array[69] = -14774017
                array[70] = -5103070
                array[71] = -1296
                array[72] = -14513374
                array[73] = -65281
                array[74] = -2302756
                array[75] = -460545
                array[76] = -10496
                array[77] = -2448096
                array[78] = -8355712
                array[79] = -16744448
                array[80] = -5374161
                array[81] = -983056
                array[82] = -38476
                array[83] = -3318692
                array[84] = -11861886
                array[85] = -16
                array[86] = -989556
                array[87] = -1644806
                array[88] = -3851
                array[89] = -8586240
                array[90] = -1331
                array[91] = -5383962
                array[92] = -1015680
                array[93] = -2031617
                array[94] = -329006
                array[95] = -2894893
                array[96] = -7278960
                array[97] = -18751
                array[98] = -24454
                array[99] = -14634326
                array[100] = -7876870
                array[101] = -8943463
                array[102] = -5192482
                array[103] = -32
                array[104] = -16711936
                array[105] = -13447886
                array[106] = -331546
                array[107] = -65281
                array[108] = -8388608
                array[109] = -10039894
                array[110] = -16777011
                array[111] = -4565549
                array[112] = -7114533
                array[113] = -12799119
                array[114] = -8689426
                array[115] = -16713062
                array[116] = -12004916
                array[117] = -3730043
                array[118] = -15132304
                array[119] = -655366
                array[120] = -6943
                array[121] = -6987
                array[122] = -8531
                array[123] = -16777088
                array[124] = -133658
                array[125] = -8355840
                array[126] = -9728477
                array[127] = -23296
                array[128] = -47872
                array[129] = -2461482
                array[130] = -1120086
                array[131] = -6751336
                array[132] = -5247250
                array[133] = -2396013
                array[134] = -4139
                array[135] = -9543
                array[136] = -3308225
                array[137] = -16181
                array[138] = -2252579
                array[139] = -5185306
                array[140] = -8388480
                array[141] = -65536
                array[142] = -4419697
                array[143] = -12490271
                array[144] = -7650029
                array[145] = -360334
                array[146] = -744352
                array[147] = -13726889
                array[148] = -2578
                array[149] = -6270419
                array[150] = -4144960
                array[151] = -7876885
                array[152] = -9807155
                array[153] = -9404272
                array[154] = -1286
                array[155] = -16711809
                array[156] = -12156236
                array[157] = -2968436
                array[158] = -16744320
                array[159] = -2572328
                array[160] = -40121
                array[161] = -12525360
                array[162] = -1146130
                array[163] = -663885
                array[164] = -1
                array[165] = -657931
                array[166] = -256
                array[167] = -6632142
            return cls.array
        
    Table._color_ = ARGB
        
WT_COLOR = TypeVar('WT_COLOR', bound=Color.IColor)
WT_COLORALPHA = TypeVar('WT_COLORALPHA', bound=Color.IColorAlpha)