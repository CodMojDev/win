from .window import *

EM_SETCUEBANNER   = ECM_FIRST + 1
EM_GETCUEBANNER   = ECM_FIRST + 2
EM_REDO = WM_USER + 84

class Edit(Control):
    """
    Win32 Edit common control.
    """
    
    class ExtendedStyles(BitGroup):
        edit: 'Edit'
        
        def __init__(self, edit: 'Edit'):
            self.edit = edit
            
        @property
        def value(self) -> int:
            return self.edit.send(EM_GETEXTENDEDSTYLE)
        
        @value.setter
        def value(self, value: int):
            self.edit.send(EM_SETEXTENDEDSTYLE, value, value)
    
    on_update: MultiEvent
    on_edit_vscroll: MultiEvent
    on_edit_hscroll: MultiEvent
    on_changed: MultiEvent
    on_limit_reached: MultiEvent
    on_out_of_memory: MultiEvent
    on_realigned_to_rtl: MultiEvent
    on_realigned_to_ltr: MultiEvent
    extended_styles: ExtendedStyles
    
    def __init__(self, width: int, height: int, parent: int | HWND, 
                 identifier: int | HMENU, text: str = '', readonly: bool = False):
        super().__init__(parent, identifier)
        self.class_name = 'EDIT'
        self._text = text
        self._width = width
        self._height = height
        if readonly:
            self.styles.add(ES_READONLY)
    
    def headless_init(self):
        super().headless_init()
        self.on_changed = MultiEvent()
        self.on_update = MultiEvent()
        self.on_edit_vscroll = MultiEvent()
        self.on_edit_hscroll = MultiEvent()
        self.on_realigned_to_rtl = MultiEvent()
        self.on_realigned_to_ltr = MultiEvent()
        self.on_out_of_memory = MultiEvent()
        self.on_limit_reached = MultiEvent()
        self.extended_styles = self.ExtendedStyles(self)
            
    @property
    def selection(self) -> tuple[int, int]:
        selStart = DWORD()
        selEnd = DWORD()
        self.send(EM_GETSEL, byref(selStart), byref(selEnd))
        return (selStart.value, selEnd.value)
    
    @selection.setter
    def selection(self, selection: tuple[int, int]):
        self.send(EM_SETSEL, selection[0], selection[1])
        
    def undo(self):
        """
        Undo the changes to edit control.
        """
        self.send(EM_UNDO)
        
    def redo(self):
        """
        Redo the changes to edit control.
        """
        self.send(EM_REDO)
    
    @property
    def readonly(self) -> bool:
        return self.style & ES_READONLY
    
    @readonly.setter
    def readonly(self, readonly: bool):
        self.send(EM_SETREADONLY, readonly)
        
    def create(self, x: int = 0, y: int = 0, relative: int | HWND = NULL):
        """
        Create the edit control.
        """
        super().create(self._width, self._height, x, y, self._text, relative)
        
    @property
    def cue_banner(self) -> str:
        buf = create_unicode_buffer(256)
        self.send(EM_GETCUEBANNER, buf, 256)
        return buf.value
    
    @cue_banner.setter
    def cue_banner(self, cue_banner: str):
        buf = create_unicode_buffer(cue_banner)
        self.post(EM_SETCUEBANNER, FALSE, buf)
        
    def get_line(self, index: int) -> str:
        """
        Get the edit control line.
        """
        buf = create_unicode_buffer(512)
        i_cast(buf, PWORD)[0] = 512
        self.send(EM_GETLINE, index, buf)
        return buf.value
    
    @property
    def current_line(self) -> int:
        return self.send(EM_LINEFROMCHAR, -1)
    
    @property
    def line_count(self) -> int:
        return self.send(EM_GETLINECOUNT)
    
    def balloon(self, icon: int, title: str, text: str):
        title_buffer = create_unicode_buffer(title)
        text_buffer = create_unicode_buffer(text)
        
        tip = EDITBALLOONTIP()
        tip.cbStruct = tip.size()
        tip.pszTitle = i_cast(title_buffer, LPCWSTR)
        tip.pszText = i_cast(text_buffer, LPCWSTR)
        tip.ttiIcon = icon
        
        self.send(EM_SHOWBALLOONTIP, 0, tip.ref())
    
    def hide_balloon(self):
        self.send(EM_HIDEBALLOONTIP)
    
    @property
    def number(self) -> int:
        return int(self.text)
    
    @number.setter
    def number(self, number: int):
        self.text = str(number)
    
    @property
    def zoom(self) -> float:
        numerator = DWORD()
        denominator = DWORD()
        self.send(EM_GETZOOM, byref(numerator), byref(denominator))
        return numerator.value / denominator.value
    
    @zoom.setter
    def zoom(self, zoom: float):
        self.send(EM_SETZOOM, round(zoom * 100), 100)
    
    def line_from_char(self, char: int) -> int:
        return self.send(EM_LINEFROMCHAR, char)
    
    def line_index(self, line: int) -> int:
        return self.send(EM_LINEINDEX, line)
    
    def limit(self, limit: int):
        self.send(EM_LIMITTEXT, limit)
    
    @property
    def undoable(self) -> bool:
        return self.send(EM_CANUNDO) == TRUE
    
    def undo(self):
        self.send(EM_UNDO)
    
    def paste(self):
        self.send(WM_PASTE)
    
    def clear_selected(self):
        self.send(WM_CLEAR)
    
    def copy_selected(self):
        self.send(WM_COPY)
    
    def cut_selected(self):
        self.send(WM_CUT)
        
    def replace_selection(self, string: str, undoable: bool = True):
        self.send(EM_REPLACESEL, undoable, string)
    
    def parent_window_on_command(self, identifier: int, notify_code: int, hwnd: int):
        if identifier == self.identifier:
            if notify_code == EN_ALIGN_LTR_EC:
                self.on_realigned_to_ltr.execute()
            elif notify_code == EN_ALIGN_RTL_EC:
                self.on_realigned_to_rtl.execute()
            elif notify_code == EN_UPDATE:
                self.on_update.execute()
            elif notify_code == EN_CHANGE:
                self.on_changed.execute()
            elif notify_code == EN_ERRSPACE:
                self.on_out_of_memory.execute()
            elif notify_code == EN_HSCROLL:
                self.on_edit_hscroll.execute()
            elif notify_code == EN_VSCROLL:
                self.on_edit_vscroll.execute()
            elif notify_code == EN_SETFOCUS:
                self.on_nm_focus_changed.execute()
            elif notify_code == EN_KILLFOCUS:
                self.on_nm_focus_lost.execute()
            else:
                super().parent_window_on_command(identifier, notify_code, hwnd)