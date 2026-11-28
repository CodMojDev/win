from .window import *
from win.abs.core.iathook import *
from .richedit import *
import winreg
from win.commdlg import *
from win.defbase_module import *
from win.abs.core.detours import *

class DarkModeUtil:
    """
    Utilities for Dark Mode.
    """
    _USER_ENABLED: ClassVar[bool | None] = None
    ON_MANAGED_CHANGE: ClassVar[MultiEvent] = MultiEvent()
    
    @classmethod
    def enabled(cls) -> bool:
        """
        Check Dark Mode is enabled.
        """
        
        if cls._USER_ENABLED is not None:
            return cls._USER_ENABLED
        
        try:
            with winreg.OpenKey(
                winreg.HKEY_CURRENT_USER, 
                'SOFTWARE\\Microsoft\\Windows\\'
                'CurrentVersion\\Themes\\Personalize') as key_Personalize:
                value_AppsUseLightTheme = winreg.QueryValueEx(key_Personalize, 'AppsUseLightTheme')[0]
            return value_AppsUseLightTheme == 0
        except:
            cls._USER_ENABLED = False
            return False
        
    @classmethod
    def enable(cls):
        """
        Enable Dark Mode.
        """
        cls._USER_ENABLED = True
        cls.ON_MANAGED_CHANGE.execute(True)
        
    @classmethod
    def disable(cls):
        """
        Disable Dark Mode.
        """
        cls._USER_ENABLED = False
        cls.ON_MANAGED_CHANGE.execute(False)
        
    @classmethod
    def reset(cls):
        """
        Reset Dark Mode user settings.
        """
        cls._USER_ENABLED = None
        cls.ON_MANAGED_CHANGE.execute(None)
        
    @classmethod
    def usersetted(cls) -> bool:
        """
        Check Dark Mode settings is user-setted.
        """
        return cls._USER_ENABLED is not None

@uxtheme.foreign(BOOL, BOOL, ordinal=135)
def AllowDarkModeForApp_Or_SetPreferredAppMode(n: int) -> int: ...

@uxtheme.foreign(VOID, ordinal=136)
def FlushMenuThemes(): ...

@uxtheme.foreign(VOID, ordinal=104)
def RefreshImmersiveColorPolicyState(): ...

@uxtheme.foreign(BOOL, HWND, BOOL, ordinal=133)
def AllowDarkModeForWindow(hWnd: int, allow: int) -> int: ...

IMMERSIVE_HC_CACHE_MODE = UINT
IHCM_USE_CACHED_VALUE = 0
IHCM_REFRESH = 1

@uxtheme.foreign(UINT, UINT, UINT, BOOL, IMMERSIVE_HC_CACHE_MODE, ordinal=95)
def GetImmersiveColorFromColorSetEx(dwImmersiveColorSet: int, dwImmersiveColorType: int, bIgnoreHighContrast: int, dwHighContrastCacheMode: int) -> int: ...

@uxtheme.foreign(INT, LPWSTR, ordinal=96)
def GetImmersiveColorTypeFromName(pName: WT_LPWSTR) -> int: ...

@uxtheme.foreign(INT, BOOL, BOOL, ordinal=98)
def GetImmersiveUserColorSetPreference(bForceCheckRegistry: int, bSkipCheckOnFail: int) -> int: ...

@uxtheme.foreign(PTR(LPWSTR), UINT, ordinal=100)
def GetImmersiveColorNamedTypeByIndex(dwImmersiveColorIndex: int) -> IPointer[LPWSTR]: ...

@uxtheme.foreign(UINT, ordinal=105)
def GetImmersiveDefaultColorSet() -> int: ...

class ImmersiveColors:
    _COLOR_SET: ClassVar[int] = GetImmersiveDefaultColorSet()
    _COLOR_CACHE: ClassVar[dict[str, int]] = {}

    @classmethod
    def update(cls):
        cls._COLOR_SET = GetImmersiveUserColorSetPreference(True, False)
        cls._COLOR_CACHE.clear()

    def __class_getitem__(cls, name: str) -> Color.ABGR:
        index = cls._COLOR_CACHE.get(name, None)
        if index is None:
            index = GetImmersiveColorTypeFromName('Immersive' + name)
            if index == -1:
                raise KeyError(f"'{name}'")
            cls._COLOR_CACHE[name] = index
        return Color.ABGR(GetImmersiveColorFromColorSetEx(cls._COLOR_SET, index, False, IHCM_USE_CACHED_VALUE))

@user32.foreign(VOID, LPCOLORREF, LPCOLORREF, INT)
def SetSysColorsTemp(pColors: IPointer[COLORREF], pReserved: IPointer[COLORREF], dwCount: int) -> int: ...

class DarkModeWindow(Window):
    _DARK_MODE_ENABLED: ClassVar[bool] = False
    _DARK_MODE_USERSETTED: ClassVar[bool] = False
    _DARK_MODE_CHANGED: ClassVar[MultiEvent] = MultiEvent()
    _internal_explorerscrollbar_name: ClassVar[LPWSTR | None] = None
    _internal_pfunction_OpenNcThemeData: ClassVar[FARPROC | None] = None
    _internal_pfunction_GetSysColor: ClassVar[FARPROC | None] = None
    _internal_pfunction_FillRect: ClassVar[FARPROC | None] = None
    _internal_pfunction_GetThemeColor: ClassVar[FARPROC | None] = None
    _internal_pfunction_DrawThemeText: ClassVar[FARPROC | None] = None
    _internal_pfunction_GetSysColorBrush: ClassVar[FARPROC | None] = None
    _internal_pfunction_DrawThemeBackground: ClassVar[FARPROC | None] = None
    _internal_original_GetSysColor: ClassVar[Callable[[int], int] | None] = None
    _internal_original_GetSysColorBrush: ClassVar[Callable[[int], int] | None] = None
    _internal_cached_sysbrushes: ClassVar[dict[int, Brush]] = {}
    _CTRL_COLORED_BRUSH: ClassVar[Brush | None] = None
    
    def __init__(self):
        super().__init__()
        # Dark Mode visibility presented in Windows 10
        # since 17666 build, if build number <17666 then
        # dark mode is forcely disabled and physically
        # can't draw dark theme by system API
        if cpreproc.get_build() >= 17666:
            # subscribe on Window events:
            # WM_CREATE, WM_SETTINGCHANGE, 
            # WM_DESTROY, WM_PARENTNOTIFY
            self.on_create += self._darkmode_window_created
            self.on_setting_change += self._darkmode_window_setting_changed
            self.on_destroy += self._darkmode_window_destroyed
            self.on_parent_notify += self._darkmode_window_parentnotify
            self._DARK_MODE_CHANGED += self._darkmode_window_mode_changed
    
    @classmethod
    def _init_darkmode_iathooks(cls):
        cls._internal_explorerscrollbar_name = LPWSTR('Explorer::ScrollBar')
        @uxtheme.foreign(HTHEME, HWND, LPWSTR, ordinal=49)
        def OpenNcThemeData(hWnd: int, classList: WT_LPWSTR) -> int: ...
        FN_OpenNcThemeData = WINAPI(HTHEME, HWND, LPWSTR)
        FN_GetSysColor = WINAPI(DWORD, INT)
        FN_FillRect = WINAPI(BOOL, HDC, LPRECT, HBRUSH)
        FN_GetThemeColor = WINAPI(HRESULT, HTHEME, INT, INT, INT, LPCOLORREF)
        FN_DrawThemeText = WINAPI(HRESULT, HTHEME, HDC, INT, INT, LPCWSTR, INT, DWORD, DWORD, LPCRECT)
        FN_GetSysColorBrush = WINAPI(HBRUSH, INT)
        FN_DrawThemeBackground = WINAPI(HRESULT, HTHEME, HDC, INT, INT, LPCRECT, LPCRECT)
        def _OpenNcThemeData(hWnd: int, classList: LPWSTR) -> int:
            if cls._DARK_MODE_ENABLED:
                if classList.value == 'ScrollBar':
                    classList = cls._internal_explorerscrollbar_name
                    hWnd = None
            return OpenNcThemeData(hWnd, classList)
        def _FillRect(hDC: int, lprc: IPointer[RECT], hbr: int):
            managed = False
            if cls._DARK_MODE_ENABLED:
                if hbr >= (COLOR_SCROLLBAR + 1) and hbr <= (COLOR_MENUBAR + 1):
                    hbr = CreateSolidBrush(cls._GetSysColor(hbr - 1))
                    managed = True
            result = FillRect(hDC, lprc, hbr)
            if cls._DARK_MODE_ENABLED and managed:
                DeleteObject(hbr)
            return result
        def _GetThemeColor(hTheme: int, iPartId: int, iStateId: int, iPropId: int, pColor: IPointer[COLORREF]) -> int:
            if cls._DARK_MODE_ENABLED:
                pass
            return GetThemeColor(hTheme, iPartId, iStateId, iPropId, pColor)
        def _DrawThemeText(
            hTheme: int | HANDLE, hdc: int | HANDLE, iPartId: int, iStateId: int,
            pszText: str | LPCWSTR, cchText: int, dwTextFlags: int,
            dwTextFlags2: int, pRect: IPointer[RECT]) -> int:
            if cls._DARK_MODE_ENABLED:
                themeName = create_unicode_buffer(8)
                GetThemeClass(hTheme, themeName, 8)
                if themeName.value.lower() in ('button', 'tab'):
                    opts = DTTOPTS()
                    opts.dwSize = sizeof(DTTOPTS)
                    opts.dwFlags = DTT_TEXTCOLOR
                    opts.crText = int(Color.BGR.string('#ffffff'))
                    return DrawThemeTextEx(hTheme, hdc, iPartId, iStateId, pszText, cchText, dwTextFlags, pRect, opts.ref())
            return DrawThemeText(hTheme, hdc, iPartId, iStateId, pszText, cchText, dwTextFlags, dwTextFlags2, pRect)
        def _DrawThemeBackground(
            hTheme: int | HANDLE, hdc: int | HANDLE, iPartId: int, iStateId: int, 
            pRect: IPointer[RECT], pClipRect: IPointer[RECT]) -> int:
            class_name = create_unicode_buffer(4)
            GetThemeClass(hTheme, class_name, 4)
            if class_name.value.lower() == 'tab':
                dc = DC.foreign_owner(hdc)
                rect = i_cast_value(pRect, Rect)
                VisualStyleElements.Tab
                if iPartId in (1, 2, 3, 4, 5, 6, 7, 8): # Tab Items / Edges
                    border_color = '#9B9B9B'
                    if iStateId == 1: # Normal
                        bk_color = '#333333'
                    elif iStateId == 2: # Hot
                        bk_color = '#454545'
                    elif iStateId == 3: # Selected
                        bk_color = '#666666'
                    elif iStateId == 4: # Disabled:
                        border_color = '#404040'
                        bk_color = '#333333'
                    with Pen.create(PS_SOLID, 1, Color.BGR.string(border_color)) as pen, dc.select_ex(pen), dc.select_ex(Brush.stock(NULL_BRUSH)):
                        dc.rectangle(rect)
                        bk_rect = rect.copy()
                        bk_rect.left += 1
                        bk_rect.top += 1
                        bk_rect.right -= 1
                        bk_rect.bottom -= 1
                        with dc.set_bk_color_ex(Color.BGR.string(bk_color)):
                            dc.text_out(0, 0, '', ETO_OPAQUE, bk_rect)
                    return S_OK
                elif iPartId == 9: # Pane
                    with dc.set_bk_color_ex(Color.BGR.string('#333333')):
                        dc.text_out(0, 0, '', ETO_OPAQUE, rect)
                    return S_OK
                else:
                    return DrawThemeBackground(hTheme, hdc, iPartId, iStateId, pRect, pClipRect)
            else:
                return DrawThemeBackground(hTheme, hdc, iPartId, iStateId, pRect, pClipRect)
        cls._internal_pfunction_OpenNcThemeData = FN_OpenNcThemeData(_OpenNcThemeData)
        cls._internal_pfunction_GetSysColor = FN_GetSysColor(cls._GetSysColor)
        cls._internal_pfunction_FillRect = FN_FillRect(_FillRect)
        cls._internal_pfunction_GetThemeColor = FN_GetThemeColor(_GetThemeColor)
        cls._internal_pfunction_DrawThemeText = FN_DrawThemeText(_DrawThemeText)
        cls._internal_pfunction_GetSysColorBrush = FN_GetSysColorBrush(cls._GetSysColorBrush)
        cls._internal_pfunction_DrawThemeBackground = FN_DrawThemeBackground(_DrawThemeBackground)
        with Detours.Transaction() as t:
            cls._internal_original_GetSysColor = t.attach(GetSysColor, cls._internal_pfunction_GetSysColor)
            cls._internal_original_GetSysColorBrush = t.attach(GetSysColorBrush, cls._internal_pfunction_GetSysColorBrush)
        IATHook.replace(comctl32, 'uxtheme.dll', 49, cls._internal_pfunction_OpenNcThemeData, delay_load=True)
        IATHook.replace(comdlg32, 'user32.dll', 'FillRect', cls._internal_pfunction_FillRect)
        IATHook.replace(comctl32, 'uxtheme.dll', 'GetThemeColor', cls._internal_pfunction_GetThemeColor, delay_load=True)
        IATHook.replace(comctl32, 'uxtheme.dll', 'DrawThemeText', cls._internal_pfunction_DrawThemeText, delay_load=True)
        IATHook.replace(comctl32, 'uxtheme.dll', 'DrawThemeBackground', cls._internal_pfunction_DrawThemeBackground, delay_load=True)
    
    @classmethod
    def _GetSysColorBrush(cls, index: int):
        if not cls._DARK_MODE_ENABLED:
            return cls._internal_original_GetSysColorBrush(index)
        brush = cls._internal_cached_sysbrushes.get(index, None)
        if brush is None:
            brush = Brush.create(cls._GetSysColor(index))
            cls._internal_cached_sysbrushes[index] = brush
        return brush.value
    
    @classmethod
    def _GetSysColor(cls, index: int):
        if not cls._DARK_MODE_ENABLED:
            return cls._internal_original_GetSysColor(index)
        print(index)
        if index == COLOR_SCROLLBAR:
            result = int(Color.BGR.string('#4D4D4D'))
        elif index == COLOR_BACKGROUND:
            result = int(Color.BGR.string('#202020'))
        elif index == COLOR_WINDOW:
            result = int(Color.BGR.string('#202020'))
        elif index == COLOR_HIGHLIGHT:
            result = int(Color.BGR.string('#777777'))
        elif index == COLOR_HOTLIGHT:
            result = int(Color.BGR.string('#4D4D4D'))
        elif index == COLOR_INFOTEXT:
            result = int(Color.BGR.string('#ffffff'))
        elif index == COLOR_WINDOWTEXT:
            result = int(Color.BGR.string('#ffffff'))
        elif index == COLOR_HIGHLIGHTTEXT:
            result = int(Color.BGR.string("#ffffff"))
        elif index == COLOR_WINDOWFRAME:
            result = int(Color.BGR.string('#202020'))
        elif index == COLOR_MENU:
            result = int(Color.BGR.string('#2b2b2b'))
        elif index == COLOR_MENUTEXT:
            result = int(Color.BGR.string('#ffffff'))
        elif index == COLOR_MENUHILIGHT:
            result = int(Color.BGR.string('#414141'))
        elif index == COLOR_MENUBAR:
            result = int(Color.BGR.string('#2b2b2b'))
        elif index == COLOR_BTNFACE:
            result = int(Color.BGR.string('#333333'))
        elif index == COLOR_BTNTEXT:
            result = int(Color.BGR.string('#ffffff'))
        elif index == COLOR_BTNHIGHLIGHT:
            result = int(Color.BGR.string('#666666'))
        elif index == COLOR_BTNSHADOW:
            result = int(Color.BGR.string('#9B9B9B'))
        else:
            result = cls._internal_original_GetSysColor(index)
        return result
    
    @classmethod
    def _darkmode_install_hooks(cls):
        def hook(nCode: int, wParam: int, lParam: int) -> int:
            if cls._DARK_MODE_ENABLED and nCode == HCBT_CREATEWND:
                window = Window.foreign(wParam)
                if window.class_name == '#32770':
                    window.subclass(cls._darkmode_msgbox_hook)
        ThreadLoopUnit.current().windows_hooks.append(hook)
    
    @classmethod
    def _darkmode_msgbox_hook(cls, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if msg == WM_INITDIALOG:
            window = Window.foreign(hwnd)
            module_user32 = CModule('user32.dll')
            if cpreproc.ifdef('_M_IX86'):
                dialog_proc = window.get_long(DWL_DLGPROC)
            else:
                dialog_proc = window.get_long_ptr(DWLP_DLGPROC)
            if (dialog_proc > module_user32.handle and 
                dialog_proc < module_user32.handle + module_user32.size):
                cls._darkmode_apply_darkframe(window)
                for descendant in window.descendants:
                    cls.apply_for_element(descendant)
            else:
                window.unsubclass(cls._darkmode_msgbox_hook)
        elif msg in (WM_CTLCOLORDLG, WM_CTLCOLOREDIT, WM_CTLCOLORSTATIC, WM_CTLCOLORLISTBOX, WM_CTLCOLORBTN):
            return cls._on_control_color(Window.foreign(lParam), DC.foreign_owner(wParam)).value
        elif msg == WM_THEMECHANGED:
            window = Window.foreign(hwnd)
            cls._darkmode_apply_darkframe(window)
        return None
    
    @classmethod
    def _init_darkmode_window_internals(cls):
        cls._init_darkmode_iathooks()
        ThreadLoopUnit.ON_LAUNCHED += cls._darkmode_install_hooks
        try:
            if ThreadLoopUnit.current().running:
                cls._darkmode_install_hooks()
        except: pass
    
    @classmethod
    def _init_darkmode_window(cls):
        # Dark Mode visibility presented in Windows 10
        # since 17666 build, if build number <17666 then
        # dark mode is forcely disabled and physically
        # can't draw dark theme by system API
        if cpreproc.get_build() < 17666:
            cls._DARK_MODE_ENABLED = False
            cls._DARK_MODE_USERSETTED = True
        else:
            cls._DARK_MODE_ENABLED = DarkModeUtil.enabled()
            cls._DARK_MODE_USERSETTED = DarkModeUtil.usersetted()
            
            DarkModeUtil.ON_MANAGED_CHANGE += cls._darkmode_managed_change
            # 17666-18334 AllowDarkModeForApp and 18334+ SetPreferredAppMode
            # lays on the same uxtheme.dll ordinal (135) and
            # TRUE in AllowDarkModeForApp equals AllowDark in SetPreferredAppMode
            # as TRUE = 1 and AllowDark = 1 too
            AllowDarkModeForApp_Or_SetPreferredAppMode(1)
            # refresh immersive color policy state
            RefreshImmersiveColorPolicyState()
            # flush menu themes to draw menu
            # with themed dark colors
            FlushMenuThemes()
            # refresh ImmersiveColors cache
            ImmersiveColors.update()
            # init DarkModeWindow internals
            cls._init_darkmode_window_internals()
            # set the FontDialog, FindReplaceDialog, ColorDialog darkmode callback
            import win.abs.fontdlg, win.abs.colordlg, win.abs.findreplace
            win.abs.fontdlg.FontDialog._DARK_MODE_CALLBACK = cls._darkmode_commondialog_callback
            win.abs.colordlg.ColorDialog._DARK_MODE_CALLBACK = cls._darkmode_commondialog_callback
            win.abs.findreplace.FindReplaceDialog._DARK_MODE_CALLBACK = cls._darkmode_commondialog_callback
    
    def _darkmode_window_created(self) -> bool:
        if self._DARK_MODE_ENABLED:
            # set window theme to DarkMode_Explorer
            self.set_window_theme('Explorer')
        # update dark-mode view
        self._update_darkmode_window()
        return True
    
    def _darkmode_window_destroyed(self):
        self._DARK_MODE_CHANGED -= self._darkmode_window_mode_changed
    
    def _update_darkmode_window(self):
        # reset control color brush
        self._ctrl_color_brush = None
        # (Applied only if WS_CHILD style not presented)
        if not (self.style & WS_CHILD):
            self._darkmode_apply_darkframe(self)
        # tell the window about the theme was changed
        self.send(WM_THEMECHANGED)
    
    @classmethod
    def _darkmode_apply_darkframe(cls, window: Window):
        # apply DWMWA_USE_IMMERSIVE_DARK_MODE to window
        # for dark window caption or if disabled
        # remove its attribute from window
        window.set_dwm_attribute(DWMWA_USE_IMMERSIVE_DARK_MODE, cls._DARK_MODE_ENABLED)
        # if window is visible then update its non-client frame
        if window.visible:
            foreground = Window.foreground()
            # window active -> from false to true
            if foreground == window:
                window.send(WM_NCACTIVATE, FALSE)
                window.send(WM_NCACTIVATE, TRUE)
            # window inactive -> from true to false
            else:
                window.send(WM_NCACTIVATE, TRUE)
                window.send(WM_NCACTIVATE, FALSE)
    
    def _darkmode_window_setting_changed(self, name: str, action: int):
        if name == 'ImmersiveColorSet' and not self._DARK_MODE_USERSETTED:
            # flush menu themes for dark themed colors
            FlushMenuThemes()
            # reload immersive color policy state
            RefreshImmersiveColorPolicyState()
            # update the dark mode window state
            self._darkmode_managed_change(DarkModeUtil.enabled())
            self._update_darkmode_window()
    
    def _darkmode_window_mode_changed(self):
        self._update_darkmode_window()
        
    @classmethod
    def _darkmode_commondialog_callback(cls, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if not cls._DARK_MODE_ENABLED:
            return
        if msg == WM_INITDIALOG:
            window = Window.foreign(hwnd)
            cls._darkmode_apply_darkframe(window)
            for descendant in window.descendants:
                cls.apply_for_element(descendant)
            return None
        elif msg in (WM_CTLCOLORDLG, WM_CTLCOLOREDIT, WM_CTLCOLORSTATIC, WM_CTLCOLORLISTBOX, WM_CTLCOLORBTN):
            return cls._on_control_color(Window.foreign(lParam), DC.foreign_owner(wParam)).value
        elif msg == WM_THEMECHANGED:
            window = Window.foreign(hwnd)
            cls._darkmode_apply_darkframe(window)
        return None
    
    @classmethod
    def _darkmode_managed_change(cls, value: bool | None):
        if value is None:
            cls._DARK_MODE_USERSETTED = False
            cls._DARK_MODE_ENABLED = DarkModeUtil.enabled()
        else:
            cls._DARK_MODE_USERSETTED = True
            cls._DARK_MODE_ENABLED = value
        cls._DARK_MODE_CHANGED.execute()
    
    @classmethod
    def apply_for_element(cls, window: Window):
        if cls._DARK_MODE_ENABLED:
            # check window class is in common controls list
            class_name = window.class_name.lower()
            # allow dark mode for this window
            AllowDarkModeForWindow(window, True)
            # ComboBox and ComboBoxEx32 classes is themed
            # by DarkMode_CFD::Combobox class
            if class_name in ('combobox', 'comboboxex32'):
                window.set_window_theme('CFD')
                info = COMBOBOXINFO()
                info.cbSize = sizeof(COMBOBOXINFO)
                GetComboBoxInfo(window, byref(info))
                listbox = Window.foreign(info.hwndList)
                listbox.subclass(cls._darkmode_combobox_listbox_hook)
            # BUTTON class theme is defined in DarkMode_Explorer::Button
            if class_name == 'button':
                window.set_window_theme('Explorer')
            # additionally handle and subclass the SysListView32
            # because it has SysHeader32 control in it plus
            # supports TextColor/BkColor and NM_CUSTOMDRAW
            elif class_name == 'syslistview32':
                window.set_window_theme('ItemsView')
                window.subclass(cls._darkmode_listview_hook)
                window.send(
                    LVM_SETEXTENDEDLISTVIEWSTYLE, 
                    LVS_EX_DOUBLEBUFFER, LVS_EX_DOUBLEBUFFER)
                header = Window.foreign(window.send(LVM_GETHEADER))
                if header is not None:
                    header.set_window_theme('ItemsView')
                    AllowDarkModeForWindow(header, True)
                    header.send(WM_THEMECHANGED)
            # SysTreeView32 needs subclassing coz it is
            # complex control and supports TextColor/BkColor
            # settings plus NM_CUSTOMDRAW
            elif class_name == 'systreeview32':
                window.set_window_theme('Explorer')
                window.send(
                    TVM_SETEXTENDEDSTYLE, 
                    TVS_EX_DOUBLEBUFFER, TVS_EX_DOUBLEBUFFER)
                window.subclass(cls._darkmode_treeview_hook)
            # msctls_statusbar32 needs to be hooked for custom paint
            elif class_name == 'msctls_statusbar32':
                window.subclass(cls._darkmode_statusbar_hook)
            # EDIT class theme is defined in DarkMode_CFD::Edit
            elif class_name == 'edit':
                window.set_window_theme('CFD')
            # ToolbarWindow32 class theme is defined in Dark::Toolbar
            elif class_name == 'toolbarwindow32':
                window.set_window_theme('Dark')
            elif class_name in ('richedit', 'richedit20w', 'richedit20a', 
                                'richedit50w', 'richedit50a'):
                window.subclass(cls._darkmode_richedit_hook)
                window.send(EM_SETBKGNDCOLOR, 0, int(Color.BGR.string('#212121')))
            window.send(WM_THEMECHANGED)
    
    def _darkmode_window_parentnotify(self, msg: int, args: list[Any]):
        if msg == WM_CREATE:
            # the child control was created
            window: Window
            _, window = args
            self.apply_for_element(window)
            
    @classmethod
    def _claim_ctrl_colored_brush(cls) -> Brush:
        if cls._CTRL_COLORED_BRUSH is None:
            cls._CTRL_COLORED_BRUSH = Brush.create(Color.BGR.string('#212121'))
        return cls._CTRL_COLORED_BRUSH
    
    @classmethod
    def _on_control_color(cls, window: Window, dc: DC) -> Brush:
        if not cls._DARK_MODE_ENABLED:
            return None
        dc.text_color = Color.BGR.string('#ffffff')
        dc.bk_color = Color.BGR.string('#212121')
        return cls._claim_ctrl_colored_brush()
    
    def on_control_color_edit(self, edit: Window, dc: DC) -> Brush:
        return self._on_control_color(edit, dc)
    
    def on_control_color_dialog(self, dialog: Window, dc: DC) -> Brush:
        return self._on_control_color(dialog, dc)
    
    def on_control_color_listbox(self, listbox: Window, dc: DC) -> Brush:
        return self._on_control_color(listbox, dc)
    
    def on_control_color_button(self, button: Window, dc: DC) -> Brush:
        return self._on_control_color(button, dc)
    
    @classmethod
    def _darkmode_listview_hook(cls, hwnd: int, msg: int, wParam: int, lParam: int):
        if not cls._DARK_MODE_ENABLED:
            return None
        if msg == WM_NOTIFY:
            nm = i_cast_value(lParam, NMHDR)
            code = INT(nm.code).value
            
            if code == NM_CUSTOMDRAW:
                nmcd = i_cast_value(lParam, NMCUSTOMDRAW)
                stage = nmcd.dwDrawStage
                
                if stage == CDDS_PREPAINT:
                    return CDRF_NOTIFYITEMDRAW
                elif stage == CDDS_ITEMPREPAINT:
                    dc = DC.foreign_owner(nmcd.hdc)
                    dc.text_color = Color.BGR.string('#ffffff')
                    return CDRF_DODEFAULT
        elif msg == WM_THEMECHANGED:
            window = Window.foreign(hwnd)
            color = Color.BGR.string('#ffffff')
            window.send(LVM_SETTEXTCOLOR, 0, int(color))
            color = Color.BGR.string('#2b2b2b')
            window.send(LVM_SETTEXTBKCOLOR, 0, int(color))
            window.send(LVM_SETBKCOLOR, 0, int(color))
        return None
    
    @classmethod
    def _darkmode_treeview_hook(cls, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if not cls._DARK_MODE_ENABLED:
            return None
        if msg == WM_NOTIFY:
            nm = i_cast_value(lParam, NMHDR)
            code = INT(nm.code).value
            
            if code == NM_CUSTOMDRAW:
                nmcd = i_cast_value(lParam, NMCUSTOMDRAW)
                stage = nmcd.dwDrawStage
                
                if stage == CDDS_PREPAINT:
                    return CDRF_NOTIFYITEMDRAW
                elif stage == CDDS_ITEMPREPAINT:
                    dc = DC.foreign_owner(nmcd.hdc)
                    dc.text_color = Color.BGR.string('#ffffff')
                    return CDRF_DODEFAULT
        elif msg == WM_THEMECHANGED:
            window = Window.foreign(hwnd)
            color = Color.BGR.string('#ffffff')
            window.send(TVM_SETTEXTCOLOR, 0, int(color))
            color = Color.BGR.string('#2b2b2b')
            window.send(TVM_SETBKCOLOR, 0, int(color))
        elif msg == WM_MOUSEMOVE:
            result = DefSubclassProc(hwnd, msg, wParam, lParam)
            window = Window.foreign(hwnd)
            tooltips = Window.foreign(window.send(TVM_GETTOOLTIPS))
            if tooltips:
                if 'WinAbs.ToolTips_ThemeApplied' not in tooltips.props:
                    tooltips.props['WinAbs.ToolTips_ThemeApplied'] = True
                    tooltips.set_window_theme('Explorer')
            return result
        return None
    
    @classmethod
    def _darkmode_statusbar_hook(cls, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if not cls._DARK_MODE_ENABLED:
            return None
        if msg == WM_PAINT:
            window = Window.foreign(hwnd)
            with PaintDC(hwnd) as dc:
                client = window.client_rect
                top_border = Rect.create(client.left, client.top, client.width, 1)
                old_bkcolor = dc.set_bk_color(Color.BGR.string('#3a3a3a'))
                dc.text_out(0, 0, '', ETO_OPAQUE, top_border)
                client.top += 1
                dc.bk_color = Color.BGR.string('#202020')
                dc.text_out(0, 0, '', ETO_OPAQUE, client)
                dc.bk_color = Color.BGR.string('#3a3a3a')
                count = window.send(SB_GETPARTS, lParam=NULL)
                buf = (INT * count)()
                window.send(SB_GETPARTS, count, buf)
                parts = list(buf)
                with dc.set_bk_mode_ex(TRANSPARENT):
                    with dc.set_text_color_ex(Color.BGR.string('#f0f0f0')):
                        rect = Rect()
                        for i, part in enumerate(parts):
                            window.send(SB_GETRECT, i, rect.ref())
                            if part != -1:
                                border = Rect.create(rect.right + 1, rect.top, 1, rect.height - 1)
                                dc.text_out(0, 0, '', ETO_OPAQUE, border)
                            result = window.send(SB_GETTEXTLENGTHW, i)
                            symbols = LOWORD(result)
                            buf = create_unicode_buffer(symbols+1)
                            window.send(SB_GETTEXTW, i, buf)
                            logfont = VisualStyleElements.Status.Pane.NORMAL.get_system_font(TMT_STATUSFONT, hwnd)
                            with Font.indirect(logfont) as font, dc.select_ex(font):
                                rect.left += 2
                                dc.draw_text(buf.value, rect, DT_SINGLELINE | DT_LEFT | DT_VCENTER)
                dc.bk_color = Color.BGR.string('#5a5a5a')
                # 3 Vertical blocks
                rect = Rect.create(client.right - 2 - 3, client.bottom - 2 - 3, 3, 3)
                dc.text_out(0, 0, '', ETO_OPAQUE, rect)
                rect = Rect.create(client.right - 2 - 3, client.bottom - 2 - 3 - 2 - 3, 3, 3)
                dc.text_out(0, 0, '', ETO_OPAQUE, rect)
                rect = Rect.create(client.right - 2 - 3, client.bottom - 2 - 3 - 2 - 3 - 2 - 3, 3, 3)
                dc.text_out(0, 0, '', ETO_OPAQUE, rect)
                # 2 Vertical blocks
                rect = Rect.create(client.right - 2 - 3 - 2 - 3, client.bottom - 2 - 3, 3, 3)
                dc.text_out(0, 0, '', ETO_OPAQUE, rect)
                rect = Rect.create(client.right - 2 - 3 - 2 - 3, client.bottom - 2 - 3 - 2 - 3, 3, 3)
                dc.text_out(0, 0, '', ETO_OPAQUE, rect)
                # 1 Vertical block
                rect = Rect.create(client.right - 2 - 3 - 2 - 3 - 2 - 3, client.bottom - 2 - 3, 3, 3)
                dc.text_out(0, 0, '', ETO_OPAQUE, rect)
                dc.bk_color = old_bkcolor
            return 0
        elif msg == WM_ERASEBKGND:
            return 0
        return None
    
    @classmethod
    def _darkmode_richedit_hook(cls, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if not cls._DARK_MODE_ENABLED:
            return None
        if msg in (WM_SETTEXT, WM_CLEAR, WM_CUT,
                   WM_PASTE, WM_CHAR, WM_UNICHAR,
                   EM_UNDO, WM_UNDO, EM_REDO, EM_STREAMIN,
                   EM_REPLACESEL):
            result = DefSubclassProc(hwnd, msg, wParam, lParam)
            charformat = CHARFORMAT2W()
            charformat.cbSize = sizeof(charformat)
            charformat.dwMask = CFM_COLOR
            charformat.crTextColor = int(Color.BGR.string('#ffffff'))
            SendMessageW(hwnd, EM_SETCHARFORMAT, SCF_ALL, charformat.addressof())
            return result
        return None
    
    @classmethod
    def _darkmode_combobox_listbox_hook(cls, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if not cls._DARK_MODE_ENABLED:
            return None
        if msg == WM_NCPAINT:
            dc = DC.window(hwnd)
            window = Window.foreign(hwnd)
            rect = window.rect.relative()
            dc.clip_region.exclude(rect.x + 1, rect.y, rect.width - 1 - 1, 1)
            with Pen.create(PS_SOLID, 1, Color.BGR.string('#ffffff')) as pen, dc.select_ex(pen), dc.select_ex(Brush.stock(NULL_BRUSH)):
                dc.rectangle(rect)
            return 0
        return None
    
    def _draw_darkmode_menu_bottomline(self, dc: DC | None = None):
        if not self.menu:
            return
        if dc is None:
            dc = DC.window(self)
        
        client = self.client_rect
        client = Rect.build(*self.map(None, client.split()))
        
        rect = self.rect
        client.offset_rect(-rect.left, -rect.top)
        
        client.bottom = client.top
        client.top -= 1
        
        with dc.set_bk_color_ex(Color.BGR.string('#2b2b2b')):
            dc.text_out(0, 0, '', ETO_OPAQUE, client)
            
    def on_uah_draw_menu(self, menu: UAHMENU) -> bool:
        if not self._DARK_MODE_ENABLED:
            self.send_message_indirect(WSMT_DEFAULT, self.last_message)
            return True
        
        dc = DC.foreign_owner(menu.hdc)
        self._draw_darkmode_menu_bottomline(dc)
        bar = self.get_menu_bar_info().rect
        rect = self.rect
        bar.offset_rect(-rect.left, -rect.top)
        with dc.set_bk_color_ex(Color.BGR.string('#2b2b2b')):
            dc.text_out(0, 0, '', ETO_OPAQUE, bar)
        return True
    
    def on_uah_draw_menu_item(self, item: UAHDRAWMENUITEM):
        if not self._DARK_MODE_ENABLED:
            self.send_message_indirect(WSMT_DEFAULT, self.last_message)
            return True
        
        menu = Menu.foreign_owner(item.um.hmenu)
        dc = DC.foreign_owner(item.um.hdc)
        
        self._draw_darkmode_menu_bottomline(dc)
        
        info = menu.item_info(item.umi.iPosition, MIIM_STRING)
        flags = DT_SINGLELINE | DT_CENTER | DT_VCENTER
        
        if item.dis.itemState & (ODS_HOTLIGHT | ODS_SELECTED):
            background = Color.BGR.string('#414141')
        else:
            background = Color.BGR.string('#2b2b2b')
        
        if item.dis.itemState & ODS_NOACCEL:
            flags |= DT_HIDEPREFIX
        
        options = DTTOPTS()
        options.crText = int(Color.BGR.string('#ffffff'))
        options.dwFlags = DTT_TEXTCOLOR
        
        with dc.set_bk_color_ex(background):
            dc.text_out(0, 0, '', ETO_OPAQUE, item.dis.rcItem)
        vs = VisualStyleElements.Menu.BarItem.NORMAL
        vs.draw_text(dc, info.dwTypeData.value, flags, item.dis.rcItem, options, self)
        
        return True
    
    def on_nc_activate(self, active: bool, window: Window | None) -> bool:
        self.send_message_indirect(WSMT_DEFAULT, self.last_message)
        if self._DARK_MODE_ENABLED:
            self._draw_darkmode_menu_bottomline()
        return True
    
    def on_nc_paint(self, dc: DC, region: Region) -> bool:
        self.send_message_indirect(WSMT_DEFAULT, self.last_message)
        if self._DARK_MODE_ENABLED:
            self._draw_darkmode_menu_bottomline(dc)
        return True
    
    def is_darkmode(self):
        return self._DARK_MODE_ENABLED
    
DarkModeWindow._init_darkmode_window()