from .window import *
import xml.etree.ElementTree as ET

class IWxtPropertiesRoot(IInterface):
    @interface_abstract_method
    def properties(self) -> list['IWxtProperty']: ...
    
    def __getitem__(self, name: str) -> 'IWxtProperty':
        names = name.split('.')
        for p in self.properties():
            if p.name() == names[0]:
                if len(names) > 1:
                    return p['.'.join(names[1:])]
                return p
        raise KeyError('"' + name + '"')

class IWxtProperty(IWxtPropertiesRoot):
    setted: MultiEvent
    
    @interface_abstract_method
    def get(self) -> str: ...
    
    @interface_abstract_method
    def indirect_get(self) -> Any: ...
    
    @interface_abstract_method
    def set(self, value: str): ...
    
    @interface_abstract_method
    def indirect_set(self, value: Any): ...
    
    @interface_abstract_method
    def name(self) -> str: ...
    
    def copy(self, property: 'IWxtProperty'):
        property.indirect_set(self.indirect_get())

class IWxtPropertyStore(IWxtPropertiesRoot):
    pass

class NamedProperty(IWxtProperty):
    _name: str
    
    def __init__(self, name: str):
        self._name = name
        
    def name(self) -> str:
        return self._name

class ParentProperty(NamedProperty):
    children: list[IWxtProperty]
    
    def __init__(self, name: str):
        super().__init__(name)
        self.children = []
    
    def properties(self) -> Iterable[IWxtProperty]:
        return self.children

class HostProperty(ParentProperty):
    host: TUnion['WxtHost', None]
    
    def __init__(self, host: TUnion['WxtHost', None], name: str):
        super().__init__(name)
        self.host = host

class CacheAutomationHostProperty(HostProperty):
    _value: Any | None
    _value_str: str | None
    
    def __init__(self, host: TUnion['WxtHost', None], name: str):
        super().__init__(host, name)
        self._value = None
        self._value_str = None
        self.setted = MultiEvent()
    
    def set(self, value: str):
        if self._value_str != value:
            self._value_str = value
            self.on_set(value)
            self.setted.execute()
    
    def indirect_set(self, value: Any):
        self._value = value
        self._value_str = None
        self.setted.execute()
        
    def copy(self, property: IWxtProperty):
        if isinstance(property, CacheAutomationHostProperty):
            property._value = self._value
            property._value_str = self._value_str
        else:
            super().copy(property)
    
    @interface_abstract_method
    def on_set(self, value: str):
        pass
    
    @interface_abstract_method
    def string(self):
        pass
    
    def get(self) -> str:
        if self._value_str is None:
            self._value_str = self.string()
        return self._value_str
    
    def indirect_get(self) -> Any:
        return self._value

class ContextIDOrPropertyIDProperty(CacheAutomationHostProperty):
    def on_set(self, value: str):
        self._value = value
        
    def string(self) -> str:
        return self._value or ''

class ContextableProperty(CacheAutomationHostProperty):
    def __init__(self, host: TUnion['WxtHost', None], name: str):
        super().__init__(host, name)
        self.children.append(ContextIDOrPropertyIDProperty(host, 'contextID'))
        self.children.append(ContextIDOrPropertyIDProperty(host, 'propertyID'))
    
    def copy(self, property: IWxtProperty):
        super().copy(property)
        if isinstance(property, ContextableProperty):
            self['contextID'].copy(property['contextID'])
            self['propertyID'].copy(property['propertyID'])

class SystemColorProperty(ContextableProperty):
    _color_property: 'ColorProperty'
    
    def __init__(self, color_property: 'ColorProperty', host: TUnion['WxtHost', None], name: str):
        super().__init__(host, name)
        self._color_property = color_property
    
    def on_set(self, value: str):
        color_id = ({k.lower(): v for k, v in Color.ID.__dict__.items()}).get(value, None)
        if isinstance(color_id, int):
            self._color_property.indirect_set(Color.BGR.from_id(color_id))

class ColorProperty(ContextableProperty):
    def __init__(self, host: TUnion['WxtHost', None], name: str):
        super().__init__(host, name)
        self.children.append(SystemColorProperty(self, host, 'system'))
    
    def on_set(self, value: str):
        value = value.strip().lower()
        rgb_class: type[Color.IColor] | None = None
        if value.startswith('rgb('):
            value = value[:-1][4:].strip().replace(' ', '')
            rgb_class = Color.RGB
        elif value.startswith('rgba('):
            value = value[:-1][5:].strip().replace(' ', '')
            rgb_class = Color.RGBA
        elif value.startswith('argb('):
            value = value[:-1][5:].strip().replace(' ', '')
            rgb_class = Color.ARGB
        elif value.startswith('bgr('):
            value = value[:-1][4:].strip().replace(' ', '')
            rgb_class = Color.BGR
        elif value.startswith('bgra('):
            value = value[:-1][5:].strip().replace(' ', '')
            rgb_class = Color.BGRA
        elif value.startswith('abgr('):
            value = value[:-1][5:].strip().replace(' ', '')
            rgb_class = Color.ABGR
        if rgb_class is not None:
            if value.startswith('#'):
                value = value[1:]
                self._value = rgb_class(int(value, 16))
            else:
                colors = map(int, value.split(',')[0:rgb_class.length()])
                color = rgb_class()
                if isinstance(color, Color.RGB):
                    color.r, color.g, color.b = colors
                elif isinstance(color, Color.RGBA):
                    color.r, color.g, color.b, color.a = colors
                elif isinstance(color, Color.ARGB):
                    color.a, color.r, color.g, color.b = colors
                elif isinstance(color, Color.BGR):
                    color.b, color.g, color.r = colors
                elif isinstance(color, Color.BGRA):
                    color.b, color.g, color.r, color.a = colors
                elif isinstance(color, Color.ABGR):
                    color.a, color.b, color.g, color.r = colors
                self._value = color
        else:
            if value.startswith('#'):
                value = value[1:]
                if len(value) <= 6:
                    rgb_class = Color.RGB
                else:
                    rgb_class = Color.RGBA
                self._value = rgb_class(int(value, 16))
            else:
                colors = map(int, value.split(','))
                if len(colors) == 3:
                    rgb_class = Color.RGB
                else:
                    rgb_class = Color.RGBA
                self._value = rgb_class.color(*colors)
    
    def string(self):
        pass

class IntProperty(ContextableProperty):
    def on_set(self, value: str):
        if value.endswith('rp'):
            value = value[:-2]
            self._value = round(int(value) * (DPIUtil.window(self.host) / 96.0))
        elif value.endswith('px'):
            value = value[:-2]
            self._value = int(value)
        else:
            self._value = int(value)
        
    def string(self) -> str:
        return str(self._value or 0)

class StringProperty(ContextableProperty):
    def on_set(self, value: str):
        self._value = value
        
    def string(self) -> str:
        return self._value or ''

class FloatProperty(ContextableProperty):
    _value: float
    
    def on_set(self, value: str):
        self._value = float(value)
        
    def string(self) -> str:
        return str(self._value or 0.0)

class BoolProperty(ContextableProperty):
    def on_set(self, value: str):
        self._value = value.lower().strip() in ('yes', 'true', 'ok')
        
    def string(self) -> str:
        return 'true' if self._value else 'false'

class FontProperty(ContextableProperty):
    _value: Font | None
    
    def string(self) -> str:
        if self._value is None:
            return 'MS Shell Dlg, 8pt'
        lf = self._value.object 
        named = {}
        charset = lf.lfCharSet
        if charset != DEFAULT_CHARSET:
            named['charset'] = [str(charset)]
        weight = lf.lfWeight
        styles = []
        if weight != FW_DONTCARE:
            if weight == FW_THIN:
                styles.append('Thin')
            elif weight == FW_ULTRALIGHT:
                styles.append('Ultra-Light')
            elif weight == FW_LIGHT:
                styles.append('Light')
            elif weight == FW_REGULAR:
                styles.append('Regular')
            elif weight == FW_MEDIUM:
                styles.append('Medium')
            elif weight == FW_SEMIBOLD:
                styles.append('Semi-Bold')
            elif weight == FW_BOLD:
                styles.append('Bold')
            elif weight == FW_ULTRABOLD:
                styles.append('Ultra-Bold')
            elif weight == FW_HEAVY:
                styles.append('Heavy')
        if lf.lfItalic:
            styles.append('Italic')
        if lf.lfStrikeOut:
            styles.append('Strike-Out')
        if lf.lfUnderline:
            styles.append('Underline')
        if styles:
            named['style'] = styles
        name = lf.lfFaceName.value
        named_str = ''
        for k, v in named.items():
            named_str += k
            named_str += '='
            named_str += ', '.join(v)
        if named_str:
            return f'{name}, {abs(lf.lfHeight)}px, {named_str}'
        return f'{name}, {abs(lf.lfHeight)}px'
    
    def on_set(self, value: str):
        value = value.strip()
        positional = []
        named = {}
        named_part = False
        current_named = None
        identifier_part = True
        string = ''
        
        for i, ch in enumerate(value):
            final = len(value) == i + 1
            if ch == ',' or final:
                if final:
                    string += ch
                if named_part:
                    array = current_named
                else:
                    array = positional
                array.append(string)
                string = ''
                identifier_part = False
            elif ch.isspace():
                if identifier_part:
                    string += ch
            elif ch == '=':
                named[string.lower()] = current_named = []
                named_part = True
                string = ''
            else:
                if not identifier_part:
                    identifier_part = True
                string += ch
        
        if len(positional) == 0:
            raise ValueError('Missing 2 positional arguments: fontName and fontSize.')
        if len(positional) == 1:
            raise ValueError('Missing 1 positional argument: fontSize.')
        name = positional[0]
        size = positional[1].lower()
        if size.endswith('px'):
            size = size[:-2]
            if not size.isdigit():
                raise ValueError(f'Invalid fontSize format (not an integer "{size}").')
            size = -int(size)
        elif size.endswith('pt'):
            size = size[:-2]
            if not size.isdigit():
                raise ValueError(f'Invalid fontSize format (not an integer "{size}").')
            size = -round((int(size) * DPIUtil.window(self.host)) / 72)
        elif size.endswith('rp'):
            size = size[:-2]
            if not size.isdigit():
                raise ValueError(f'Invalid fontSize format (not an integer "{size}").')
            size = -round(int(size) * (DPIUtil.window(self.host) / 96.0))
        else:
            integer = ''
            fmt = ''
            is_int = True
            for i, c in enumerate(size):
                if c.isdigit():
                    if is_int:
                        integer += c
                    else:
                        raise ValueError(f'Unparsable fontSize format ("{size}").')
                else:
                    if i == 0 and is_int:
                        raise ValueError(f'Unparsable fontSize format ("{size}").')
                    is_int = False
                    fmt += c
            integer_invalid = not integer.isdigit()
            if not fmt:
                if integer_invalid:
                    raise ValueError(f'Invalid fontSize format (not an integer "{integer}").')
                size = int(integer)
            elif integer_invalid:
                raise ValueError(f'Invalid fontSize format (not an integer "{integer}", unknown format "{fmt}")')
            raise ValueError(f'Invalid fontSize format (unknown format "{fmt}")')
        styles = named.get('style', None)
        weight = FW_DONTCARE
        italic = underline = strikeout = False
        if styles is not None:
            styles = [string.lower() for string in styles]
            if 'thin' in styles:
                weight = FW_THIN
            elif ('extralight' in styles) or ('extra-light' in styles):
                weight = FW_EXTRALIGHT
            elif ('ultralight' in styles) or ('ultra-light' in styles):
                weight = FW_ULTRALIGHT
            elif 'light' in styles:
                weight = FW_LIGHT
            elif 'normal' in styles:
                weight = FW_NORMAL
            elif 'regular' in styles:
                weight = FW_REGULAR
            elif 'medium' in styles:
                weight = FW_MEDIUM
            elif ('semibold' in styles) or ('semi-bold' in styles):
                weight = FW_SEMIBOLD
            elif ('demibold' in styles) or ('demi-bold' in styles):
                weight = FW_DEMIBOLD
            elif 'bold' in styles:
                weight = FW_BOLD
            elif ('extrabold' in styles) or ('extra-bold' in styles):
                weight = FW_EXTRABOLD
            elif ('ultrabold' in styles) or ('ultra-bold' in styles):
                weight = FW_ULTRABOLD
            elif 'heavy' in styles:
                weight = FW_HEAVY
            elif 'black' in styles:
                weight = FW_BLACK
            if 'italic' in styles:
                italic = True
            elif ('underline' in styles) or ('underlined' in styles):
                underline = True
            elif ('strikeout' in styles) or ('strike-out' in styles):
                strikeout = True
        charset = named.get('charset', None)
        if charset is None:
            charset = DEFAULT_CHARSET
        else:
            try:
                charset = int(charset[0])
            except ValueError:
                raise ValueError(f'Invalid charset format (not an integer "{charset[0]}")') from None
            except IndexError:
                raise ValueError(f'Invalid charset format (empty charset "")') from None
        self._value = Font.create(name, size, weight, 0, 0, weight, italic, underline, strikeout, charset)

class HostPropertyStore(IWxtPropertyStore):
    _properties: list[IWxtProperty]
    
    def __init__(self):
        self._properties = []
        
    def properties(self) -> list[IWxtProperty]:
        return self._properties

class WxtThemeState:
    class WxtPainter:
        class PropertyStore(IWxtPropertyStore):
            ps: list[IWxtProperty]
            
            def __init__(self):
                self.ps = []
                
            def properties(self) -> list[IWxtProperty]:
                return self.ps
        
        ps: PropertyStore
        state: 'WxtThemeState'
        
        def __init__(self, state: 'WxtThemeState'):
            self.state = state
            self.ps = self.PropertyStore()
            self.init_properties(self.ps)
            
        def paint(self, host: 'WxtHost', dc: DC) -> IWxtPropertyStore:
            ps = self.PropertyStore()
            self.init_properties(ps)
            current = None
            for state in host._theme.states:
                if state.name == host.state:
                    current = state
                    break
            if current is None:
                current = self.state.base_state
            self._apply_context_to_properties(host, current, ps, self.ps)
            return ps
        
        def init_properties(self, ps: IWxtPropertyStore): ...
        
        def _apply_context_to_properties(self, host: 'WxtHost', current: 'WxtThemeState', p: IWxtPropertiesRoot, original: IWxtPropertiesRoot):
            if isinstance(p, ContextIDOrPropertyIDProperty): return
            if isinstance(p, IWxtProperty) and isinstance(original, IWxtProperty):
                context_id = original['contextID'].indirect_get()
                value = current.properties.get(context_id, None)
                original.copy(p)
                if value is not None:
                    p.set(value)
                else:
                    property_id = original['propertyID'].indirect_get()
                    value = host._element.properties.get(property_id, None)
                    if value is not None:
                        p.set(value)
            for subproperty in p.properties():
                self._apply_context_to_properties(host, current, subproperty, original[subproperty.name()])
    
    class WxtPaint(WxtPainter):
        def init_properties(self, ps: IWxtPropertyStore):
            p = ps.properties()
            p.append(StringProperty(None, 'paintID'))
        
        def paint(self, host: 'WxtHost', dc: DC) -> IWxtPropertyStore:
            ps = super().paint(host, dc)
            host.paint(ps['paintID'].indirect_get())
            return ps
    
    class WxtRectangle(WxtPainter):
        def init_properties(self, ps: IWxtPropertyStore):
            p = ps.properties()
            p.append(IntProperty(None, 'x'))
            p.append(IntProperty(None, 'y'))
            p.append(IntProperty(None, 'width'))
            p.append(IntProperty(None, 'height'))
            p.append(ColorProperty(None, 'backgroundColor'))
            p.append(ColorProperty(None, 'borderColor'))
            p.append(IntProperty(None, 'borderWidth'))
            p.append(IntProperty(None, 'hatch'))
            
        def paint(self, host: 'WxtHost', dc: DC) -> IWxtPropertyStore:
            ps = super().paint(host, dc)
            x = ps['x'].indirect_get() or 0
            y = ps['y'].indirect_get() or 0
            width = ps['width'].indirect_get()
            height = ps['height'].indirect_get()
            if width is None:
                width = host.width - x
            if height is None:
                height = host.height - y
            if not (width and height):
                return
            rect = Rect.create(x, y, width, height)
            background: Color.IColor | None = ps['backgroundColor'].indirect_get()
            if background is None:
                brush = Brush.stock(NULL_BRUSH)
            else:
                brush = Brush.create(background.bgr(), ps['hatch'].indirect_get())
            border_width = ps['borderWidth'].indirect_get()
            if border_width:
                if (border_width % 2) == 0:
                    rect.left += 1
                    rect.top += 1
                border: Color.IColor | None = ps['borderColor'].indirect_get()
                if border is None:
                    border = Color.BGR.from_id(Color.ID.Black)
                else:
                    border = border.bgr()
                pen = Pen.create(PS_SOLID, border_width, border)
            else:
                pen = Pen.stock(NULL_PEN)
            with dc.select_ex(brush), dc.select_ex(pen):
                dc.rectangle(rect)
            return ps
                
    class WxtText(WxtPainter):
        def init_properties(self, ps: IWxtPropertyStore):
            p = ps.properties()
            p.append(StringProperty(None, 'text'))
            p.append(ColorProperty(None, 'color'))
            p.append(ColorProperty(None, 'backgroundColor'))
            p.append(FontProperty(None, 'font'))
            p.append(IntProperty(None, 'x'))
            p.append(IntProperty(None, 'y'))
            p.append(IntProperty(None, 'width'))
            p.append(IntProperty(None, 'height'))
            p.append(StringProperty(None, 'align'))
            p.append(StringProperty(None, 'valign'))
            p.append(BoolProperty(None, 'wordEllipsis'))
            p.append(BoolProperty(None, 'wordBreak'))
            
        def paint(self, host: 'WxtHost', dc: DC) -> IWxtPropertyStore:
            ps = super().paint(host, dc)
            font = ps['font'].indirect_get()
            if font is not None:
                old = dc.select(font)
            text = ps['text'].indirect_get() or ''
            background_color = ps['backgroundColor'].indirect_get()
            color = ps['color'].indirect_get()
            if color is not None:
                old_textcolor = dc.set_text_color(color)
            multiline = '\n' in text
            flags = DT_SINGLELINE if not multiline else 0
            word_break = ps['wordBreak'].indirect_get()
            if (word_break is not None and word_break) or (word_break is None and multiline):
                flags |= DT_WORDBREAK
            if ps['wordEllipsis'].indirect_get():
                flags |= DT_WORD_ELLIPSIS
            align: str | None = ps['align'].indirect_get()
            if align is not None:
                align = align.lower()
                if align == 'left':
                    flags |= DT_LEFT
                elif align == 'right':
                    flags |= DT_RIGHT
                elif align == 'center':
                    flags |= DT_CENTER
            valign: str | None = ps['valign'].indirect_get()
            if valign is not None:
                valign = valign.lower()
                if valign in ('top', 'up'):
                    flags |= DT_TOP
                elif valign in ('bottom', 'down'):
                    flags |= DT_BOTTOM
                elif valign == 'center':
                    flags |= DT_VCENTER
            if background_color is not None:
                old_bkcolor = dc.set_bk_color(background_color)
            else:
                old_bkmode = dc.set_bk_mode(TRANSPARENT)
            x = ps['x'].indirect_get() or 0
            y = ps['y'].indirect_get() or 0
            width = ps['width'].indirect_get()
            if width is None:
                width = host.width - x
            height = ps['height'].indirect_get()
            if height is None:
                height = host.height - y
            rect = Rect.create(x, y, width, height)
            if flags & (DT_CENTER | DT_VCENTER):
                text_rect = rect.copy()
                dc.draw_text(text, text_rect, (flags & DT_WORDBREAK) | DT_CALCRECT)
                text_width, text_height = text_rect.rect_size
                if flags & DT_CENTER:
                    flags &= ~DT_CENTER
                    rect.left = rect.left + ((rect.width - text_width) // 2)
                if flags & DT_VCENTER:
                    flags &= ~DT_VCENTER
                    rect.top = rect.top + ((rect.height - text_height) // 2) 
            dc.draw_text(text, rect, flags)
            if color is not None:
                dc.set_text_color(old_textcolor)
            if background_color is not None:
                dc.set_bk_color(old_bkcolor)
            else:
                dc.set_bk_mode(old_bkmode)
            if font is not None:
                dc.select(old)
            return ps

    name: str | None
    painters: list[WxtPaint]
    properties: dict[str, str]
    base_state: 'WxtThemeState'
    animation_style: int
    animation_duration: int
    TAG_TO_PAINTER: ClassVar[dict[str, type[WxtPainter]]] = {
        'paint': WxtPaint,
        'rect': WxtRectangle,
        'text': WxtText
    }
    
    def __init__(self, name: str | None):
        self.base_state = None
        self.name = name
        self.painters = []
        self.properties = {}
        self.animation_style = -1
        self.animation_duration = -1

class WxtTheme:
    name: str
    states: list[WxtThemeState]
    properties: dict[str, str]
    
    def __init__(self, name: str):
        self.name = name
        self.states = []
        self.properties = {}
        
class WxtElement:
    name: str
    properties: dict[str, str]
    
    def __init__(self, name: str):
        self.name = name
        self.properties = {}

class WxtThemeFile:
    themes: list[WxtTheme]
    elements: list[WxtElement]
    
    def __init__(self, file_path: str):
        self.themes = []
        self.elements = []
        xml = ET.parse(file_path)
        xml_root = xml.getroot()
        if xml_root.tag.lower() != 'elements':
            raise ValueError('Invalid Theme file: Root tag is not <elements>.')
        for xml_root_element in xml_root:
            if xml_root_element.tag.lower() == 'theme':
                xml_theme_attributes = {k.lower(): v for k, v in xml_root_element.attrib.items()}
                if 'name' not in xml_theme_attributes:
                    raise ValueError('Invalid Theme file: Theme without name.')
                theme = WxtTheme(xml_theme_attributes['name'])
                self.themes.append(theme)
                for xml_theme_element in xml_root_element:
                    if xml_theme_element.tag.lower() == 'state':
                        xml_state_attributes = {k.lower(): v for k, v in xml_theme_element.attrib.items()}
                        state_name = xml_state_attributes.get('name', None)
                        state = WxtThemeState(state_name)
                        theme.states.append(state)
                        for xml_state_element in xml_theme_element:
                            if xml_state_element.tag.lower() == 'painters':
                                animation_count = 0
                                for xml_painter_element in xml_state_element:
                                    if xml_painter_element.tag.lower() == 'animation':
                                        animation_count += 1
                                        xml_animation_attributes = {k.lower(): v for k, v in xml_painter_element.attrib.items()}
                                        style = xml_animation_attributes.get('style', 'linear').lower().strip()
                                        if style == 'linear':
                                            style = BPAS_LINEAR
                                        elif style == 'cubic': 
                                            style = BPAS_CUBIC
                                        elif style == 'sine':
                                            style = BPAS_SINE
                                        elif style == 'none':
                                            style = BPAS_NONE
                                        else:
                                            raise ValueError(f'Invalid Theme file: Unknown animation style "{style}".')
                                        state.animation_style = style
                                        state.animation_duration = int(xml_animation_attributes.get('duration', '0'))
                                    else:
                                        painter = self._process_theme_state_painter(state, xml_painter_element)
                                        state.painters.append(painter)
                                if animation_count > 1:
                                    raise ValueError('Invalid Theme file: >1 Animation. Must be from 0 to 1 animations.')
                            elif xml_state_element.tag.lower() == 'property':
                                xml_state_property_attributes = {k.lower(): v for k, v in xml_state_element.attrib.items()}
                                property_name = xml_state_property_attributes.get('name', None)
                                if property_name is None:
                                    raise ValueError('Invalid Theme file: Theme State Property without name.')
                                state.properties[property_name] = xml_state_element.text
                            else:
                                raise ValueError(f'Invalid Theme file: Unknown tag <{xml_state_element.tag}> in <state> section.')
                    elif xml_theme_element.tag.lower() == 'property':
                        xml_theme_property_attributes = {k.lower(): v for k, v in xml_theme_element.attrib.items()}
                        property_name = xml_theme_property_attributes.get('name', None)
                        if property_name is None:
                            raise ValueError('Invalid Theme file: Theme Property without name.')
                        theme.properties[property_name] = xml_theme_element.text
                    else:
                        raise ValueError(f'Invalid Theme file: Unknown tag <{xml_theme_element.tag}> in <theme name="{theme.name}">.')
                for state in theme.states:
                    if state.name is None:
                        base_state = state
                        break
                try:
                    base_state
                except NameError:
                    base_state = WxtThemeState(None)
                
                for state in theme.states:
                    state.base_state = base_state
            elif xml_root_element.tag.lower() == 'element':
                xml_element_attributes = {k.lower(): v for k, v in xml_root_element.attrib.items()}
                name = xml_element_attributes.get('name', None)
                if name is None:
                    raise ValueError(f'Invalid Theme file: Element without name.')
                element = WxtElement(name)
                self.elements.append(element)
                for xml_property in xml_root_element:
                    if xml_property.tag.lower() != 'property':
                        raise ValueError(f'Invalid Theme file: Unknown tag <{xml_property.tag}> in <element> section.')
                    xml_property_attributes = {k.lower(): v for k, v in xml_property.attrib.items()}
                    name = xml_property_attributes.get('name', None)
                    if name is None:
                        raise ValueError(f'Invalid Theme file: Element property without name.')
                    element.properties[name] = xml_property.text
            else:
                raise ValueError(f'Invalid Theme file: Unknown tag <{xml_root_element.tag}> in <themes> section.')

    def _process_theme_state_painter(self, state: WxtThemeState, xml_painter: ET.Element) -> WxtThemeState.WxtPainter:
        for tag, t_painter in WxtThemeState.TAG_TO_PAINTER.items():
            if xml_painter.tag.lower() == tag:
                painter = t_painter(state)
                if isinstance(painter, WxtThemeState.WxtText):
                    painter.ps['text'].set(xml_painter.text)
                for k, v in xml_painter.attrib.items():
                    painter.ps[k].set(v)
                return painter
        raise ValueError(f'Invalid Theme file: Unknown theme state painter "{xml_painter.tag}".')

class WxtThemeManager:
    files: ClassVar[list[WxtThemeFile]] = []
    
    @classmethod
    def load(cls, file: str):
        cls.files.append(WxtThemeFile(file))
        
    @classmethod
    def find(cls, theme: str) -> WxtTheme:
        for file in cls.files:
            for t in file.themes:
                if t.name == theme:
                    return t
        raise KeyError(f'No such theme: "{theme}".')
        
    @classmethod
    def find_element(cls, element: str) -> WxtElement:
        for file in cls.files:
            for e in file.elements:
                if e.name == element:
                    return e
        raise KeyError(f'No such element: "{element}".')

class WxtHost(Control):
    class PropertyStore:
        ps: IWxtPropertyStore
        
        def __init__(self, ps: IWxtPropertyStore):
            self.ps = ps
        
        def __getitem__(self, name: str) -> IWxtProperty:
            for p in self.ps.properties():
                if p.name() == name:
                    return p
            raise KeyError('"' + name + '"')
    
    _ps: IWxtPropertyStore
    _theme: WxtTheme | None
    state: str | None
    _element_name: str
    _element: WxtElement
    _initial_paint: bool
    
    def __init__(self, element_name: str | None, parent: Window | None = None, identifier: str | int | None = None):
        if isinstance(identifier, str):
            identifier = Identifiers[identifier]
        super().__init__(parent, identifier)
        self._element_name = element_name
        self.class_style |= CS_HREDRAW | CS_VREDRAW
        self.init_property_store()
        self.init_properties()
        if element_name is not None:
            element = self._element = WxtThemeManager.find_element(element_name)
            for k, v in element.properties.items():
                try:
                    self._ps[k].set(v)
                except KeyError: continue
        self._theme = None
        self.state = None
        self.on_set_font += self._on_set_font
        self.on_set_text += self._on_set_text
        self._initial_paint = True
    
    @property
    def ps(self) -> IWxtPropertyStore:
        return self._ps
    
    @property
    def theme(self) -> WxtTheme | None:
        return self._theme
    
    @property
    def element_name(self) -> str:
        return self._element_name
    
    def create(self):
        super().create(
            self._ps['width'].indirect_get() or 0,
            self._ps['height'].indirect_get() or 0,
            self._ps['x'].indirect_get() or (0 if self.style & WS_CHILD else CW_USEDEFAULT),
            self._ps['y'].indirect_get() or (0 if self.style & WS_CHILD else CW_USEDEFAULT),
            self._ps['name'].indirect_get() or '')
    
    def init_property_store(self):
        self._ps = HostPropertyStore()
    
    def init_properties(self):
        p = self._ps.properties()
        p.append(FontProperty(self, 'font'))
        p.append(StringProperty(self, 'text'))
        p.append(StringProperty(self, 'name'))
        p.append(IntProperty(self, 'x'))
        p.append(IntProperty(self, 'y'))
        p.append(IntProperty(self, 'width'))
        p.append(IntProperty(self, 'height'))
        
    def _on_set_font(self, font: Font):
        self._ps['font'].indirect_set(font)
        
    def _on_set_text(self, text: str):
        self._ps['text'].indirect_set(text)
    
    def on_paint(self, dc: PaintDC) -> bool:
        if self._theme is not None:
            for state in self._theme.states:
                if not state.painters:
                    continue
                if state.name is None or self.state == state.name:
                    if state.animation_style != -1:
                        parent = self.parent
                        if isinstance(parent, WxtHost):
                            initial_paint = self._initial_paint or parent._initial_paint
                        else:
                            initial_paint = self._initial_paint
                        if initial_paint:
                            with dc.select_ex(self._ps['font'].indirect_get()):
                                for painter in state.painters:
                                    painter.paint(self, dc)
                        else:
                            if not BufferedAnimation.render(self, dc):
                                rect = self.client_rect
                                anim, dc_from, dc_to = BufferedAnimation.create(
                                    self, dc, rect, 
                                    style=state.animation_style, 
                                    duration=state.animation_duration)
                                if anim:
                                    if dc_from:
                                        dc_from.bit_blt(0, 0, 0, 0, rect.width, rect.height, dc, SRCCOPY)
                                    if dc_to:
                                        with dc_to.select_ex(self._ps['font'].indirect_get()):
                                            for painter in state.painters:
                                                painter.paint(self, dc_to)
                                else:
                                    with dc.select_ex(self._ps['font'].indirect_get()):
                                        for painter in state.painters:
                                            painter.paint(self, dc)
                    else:
                        with dc.select_ex(self._ps['font'].indirect_get()):
                            for painter in state.painters:
                                painter.paint(self, dc)
        self._initial_paint = False
        return True
    
    def on_erase_background(self, dc: DC) -> bool:
        return True
    
    def paint(self, paint_id: str):
        pass
    
    def apply(self, theme: str):
        t = WxtThemeManager.find(theme)
        for k, v in t.properties.items():
            self._ps[k].set(v)
        self._theme = t
        
    def on_size(self, flags: int, width: int, height: int) -> bool:
        self._initial_paint = True
        return True
    
    def on_get_text(self) -> str | None:
        return self.ps['text'].indirect_get()
    
    def on_get_font(self) -> Font | None:
        return self.ps['font'].indirect_get()