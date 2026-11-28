from .edit import *

msftedit = get_win_library('msftedit.dll')
riched20 = get_win_library('riched20.dll')
riched32 = get_win_library('riched32.dll')

CFE_BOLD            = 0x00000001
CFE_ITALIC          = 0x00000002
CFE_UNDERLINE       = 0x00000004
CFE_STRIKEOUT       = 0x00000008
CFE_PROTECTED       = 0x00000010
CFE_LINK            = 0x00000020
CFE_AUTOCOLOR       = 0x40000000

CFM_BOLD            = 0x00000001
CFM_ITALIC          = 0x00000002
CFM_UNDERLINE       = 0x00000004
CFM_STRIKEOUT       = 0x00000008
CFM_PROTECTED       = 0x00000010
CFM_LINK            = 0x00000020
CFM_SIZE            = 0x80000000
CFM_COLOR           = 0x40000000
CFM_FACE            = 0x20000000
CFM_OFFSET          = 0x10000000
CFM_CHARSET         = 0x08000000

CFM_SMALLCAPS       = 0x00000040
CFM_ALLCAPS         = 0x00000080
CFM_HIDDEN          = 0x00000100
CFM_OUTLINE         = 0x00000200
CFM_SHADOW          = 0x00000400
CFM_EMBOSS          = 0x00000800
CFM_IMPRINT         = 0x00001000
CFM_DISABLED        = 0x00002000
CFM_REVISED         = 0x00004000

CFM_BACKCOLOR       = 0x04000000
CFM_LCID            = 0x02000000
CFM_UNDERLINETYPE   = 0x00800000
CFM_WEIGHT          = 0x00400000
CFM_SPACING         = 0x00200000
CFM_KERNING         = 0x00100000
CFM_STYLE           = 0x00080000
CFM_ANIMATION       = 0x00040000
CFM_REVAUTHOR       = 0x00008000

CFE_SUBSCRIPT       = 0x00010000
CFE_SUPERSCRIPT     = 0x00020000
CFE_SMALLCAPS       = CFM_SMALLCAPS
CFE_ALLCAPS         = CFM_ALLCAPS
CFE_HIDDEN          = CFM_HIDDEN
CFE_OUTLINE         = CFM_OUTLINE
CFE_SHADOW          = CFM_SHADOW
CFE_EMBOSS          = CFM_EMBOSS
CFE_IMPRINT         = CFM_IMPRINT
CFE_DISABLED        = CFM_DISABLED
CFE_REVISED         = CFM_REVISED
CFE_AUTOBACKCOLOR   = CFM_BACKCOLOR

CFM_SUBSCRIPT       = (CFE_SUBSCRIPT | CFE_SUPERSCRIPT)
CFM_SUPERSCRIPT     = CFM_SUBSCRIPT

SES_EMULATESYSEDIT      = 0x00000001
SES_BEEPONMAXTEXT       = 0x00000002
SES_EXTENDBACKCOLOR     = 0x00000004
SES_MAPCPS              = 0x00000008
SES_EMULATE10           = 0x00000010
SES_USECRLF             = 0x00000020
SES_NOXLTSYMBOLRANGE    = 0x00000020
SES_USEAIMM             = 0x00000040
SES_NOIME               = 0x00000080
SES_ALLOWBEEPS          = 0x00000100
SES_UPPERCASE           = 0x00000200
SES_LOWERCASE           = 0x00000400
SES_NOINPUTSEQUENCECHK  = 0x00000800
SES_BIDI                = 0x00001000
SES_SCROLLONKILLFOCUS   = 0x00002000
SES_XLTCRCRLFTOCR       = 0x00004000
SES_DRAFTMODE           = 0x00008000

SES_USECTF              = 0x00010000
SES_HIDEGRIDLINES       = 0x00020000
SES_USEATFONT           = 0x00040000
SES_CUSTOMLOOK          = 0x00080000
SES_LBSCROLLNOTIFY      = 0x00100000
SES_CTFALLOWEMBED       = 0x00200000
SES_CTFALLOWSMARTTAG    = 0x00400000
SES_CTFALLOWPROOFING    = 0x00800000
SES_LOGICALCARET        = 0x01000000
SES_WORDDRAGDROP        = 0x02000000
SES_SMARTDRAGDROP       = 0x04000000
SES_MULTISELECT         = 0x08000000
SES_CTFNOLOCK           = 0x10000000
SES_NOEASE              = 0x20000000
SES_NOFOCUSLINKNOTIFY   = 0x40000000
SES_HYPERLINKTOOLTIPS   = 0x80000000

SES_EX_NOTABLE              = 0x00000004
SES_EX_NOMATH               = 0x00000040
SES_EX_HANDLEFRIENDLYURL    = 0x00000100
SES_EX_NOTHEMING            = 0x00080000
SES_EX_NOACETATE            = 0x00100000
SES_EX_USESINGLELINE        = 0x00200000
SES_EX_MULTITOUCH           = 0x08000000
SES_EX_HIDETEMPFORMAT       = 0x10000000 
SES_EX_USEMOUSEWPARM        = 0x20000000

EM_SETCHARFORMAT = (WM_USER + 68)
EM_GETCHARFORMAT = (WM_USER + 58)
EM_SETBKGNDCOLOR = (WM_USER + 67)
EM_SETEDITSTYLE = (WM_USER + 204)
EM_GETEDITSTYLE = (WM_USER + 205)
EM_SETEDITSTYLEEX = (WM_USER + 275)
EM_GETEDITSTYLEEX = (WM_USER + 276)
EM_STREAMIN = (WM_USER + 73)
EM_SETTEXTEX = (WM_USER + 97)
SCF_SELECTION = 0x0001
SCF_WORD = 0x0002
SCF_DEFAULT = 0x0000
SCF_ALL = 0x0004
SCF_USEUIRULES = 0x0008

class CHARFORMAT2W(CStructure):
    class _U(CUnion):
        _fields_ = [
            ('dwReserved', DWORD),
            ('dwCookie', DWORD)
        ]
    _fields_ = [
        ('cbSize', UINT),
        ('dwMask', DWORD),
        ('dwEffects', DWORD),
        ('yHeight', LONG),
        ('yOffset', LONG),
        ('crTextColor', COLORREF),
        ('bCharSet', BYTE),
        ('bPitchAndFamily', BYTE),
        ('szFaceName', WCHAR * LF_FACESIZE),
        ('wWeight', WORD),
        ('sSpacing', SHORT),
        ('crBackColor', COLORREF),
        ('lcid', LCID),
        ('_u', _U),
        ('sStyle', SHORT),
        ('wKerning', WORD),
        ('bUnderlineType', BYTE),
        ('bAnimation', BYTE),
        ('bRevAuthor', BYTE),
        ('bUnderlineColor', BYTE)
    ]
    cbSize: int
    dwMask: int
    dwEffects: int
    yHeight: int
    yOffset: int
    crTextColor: int
    bCharSet: int
    bPitchAndFamily: int
    _u: _U
    szFaceName: IWideCharArray
    wWeight: int
    sSpacing: int
    crBackColor: int
    lcid: int
    dwReserved: int
    dwCookie: int
    sStyle: int
    wKerning: int
    bUnderlineType: int
    bAnimation: int
    bRevAuthor: int
    bUnderlineColor: int

class CHARFORMATW(CStructure):
    _fields_ = [
        ('cbSize', UINT),
        ('dwMask', DWORD),
        ('dwEffects', DWORD),
        ('yHeight', LONG),
        ('yOffset', LONG),
        ('crTextColor', COLORREF),
        ('bCharSet', BYTE),
        ('bPitchAndFamily', BYTE),
        ('szFaceName', WCHAR * LF_FACESIZE)
    ]
    cbSize: int
    dwMask: int
    dwEffects: int
    yHeight: int
    yOffset: int
    crTextColor: int
    bCharSet: int
    bPitchAndFamily: int
    szFaceName: IWideCharArray

class RichEdit(Edit):
    version: str
    smooth_scroll: bool
    
    def __init__(self, width: int, height: int, parent: int | HWND, 
                 identifier: int | HMENU, text: str = '', readonly: bool = False,
                 version: str = '1.0', smooth_scroll: bool = False):
        super().__init__(width, height, parent, identifier, text, readonly)
        self.version = version
        
        if version == '1.0':
            self.class_name = 'RichEdit'
        elif version in ('2.0', '3.0'):
            self.class_name = 'RichEdit20W'
        elif version in ('4.1', '5.0'):
            self.class_name = 'RichEdit50W'
        else:
            raise RuntimeError('Unknown RichEdit version.')
        
        self.smooth_scroll = smooth_scroll
        
    def set_char_format(self, char_format: CHARFORMAT2W | CHARFORMATW, flags: int = SCF_ALL):
        self.send(EM_SETCHARFORMAT, flags, char_format.ref())
        
    def window_subclass_proc(self, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if not self.smooth_scroll:
            if msg == WM_MOUSEWHEEL:
                delta = wParam >> 16 & 0xff
                if (delta >> 7) == 1:
                    self.send(WM_VSCROLL, SB_LINEDOWN)
                    self.send(WM_VSCROLL, SB_LINEDOWN)
                    self.send(WM_VSCROLL, SB_LINEDOWN)
                else:
                    self.send(WM_VSCROLL, SB_LINEUP)
                    self.send(WM_VSCROLL, SB_LINEUP)
                    self.send(WM_VSCROLL, SB_LINEUP)
                return 0
            elif msg == WM_MOUSEMOVE:
                if LOWORD(wParam) == SB_THUMBTRACK:
                    delta = wParam >> 16 & 0xff
                    if (delta >> 7) == 1:
                        self.send(WM_VSCROLL, SB_LINEDOWN)
                        self.send(WM_VSCROLL, SB_LINEDOWN)
                        self.send(WM_VSCROLL, SB_LINEDOWN)
                    else:
                        self.send(WM_VSCROLL, SB_LINEUP)
                        self.send(WM_VSCROLL, SB_LINEUP)
                        self.send(WM_VSCROLL, SB_LINEUP)
                    return 0
        return None
    
    def on_fully_created(self):
        self.subclass()