from .window import *
from win.com.comtl.baseface import *
from win.com.comtl.object import *
from win.abs.core.shell import *

class _FileDialogEx(Window):
    DIALOG_CLSID: ClassVar[CLSID | None] = None
    
    class _FileDialogEvents(CComObject, IFileDialogEvents):
        _com_map_ = [(IFileDialogEvents, IFileDialogEvents.virtual_table)]
        
        cookie: DWORD
        dialog: '_FileDialogEx'
        
        def __init__(self, dialog: '_FileDialogEx'):
            super().__init__()
            
            self.cookie = DWORD()
            self.dialog = dialog
            
            TlContext_Acquire()
            TlContext_SetVtable(self.virtual_table)
            TlOverrideInterface(self, IFileDialogEvents)
            TlContext_Release()
            
        def OnFileOk_Impl(self, pfd: IPointer[IFileDialog]) -> int:
            self.dialog.on_file_ok.execute()
            return S_OK

        def OnFolderChanging_Impl(self, pfd: IPointer[IFileDialog], psiFolder: IPointer[IShellItem]) -> int:
            self.dialog.on_folder_changing.execute(ShellItem(psiFolder.contents))
            return S_OK

        def OnFolderChange_Impl(self, pfd: IPointer[IFileDialog]) -> int:
            self.dialog.on_folder_change.execute()
            return S_OK

        def OnSelectionChange_Impl(self, pfd: IPointer[IFileDialog]) -> int:
            self.dialog.on_selection_change.execute()
            return S_OK

        def OnShareViolation_Impl(self, pfd: IPointer[IFileDialog], psi: IPointer[IShellItem], pResponse: IPointer[FDE_SHAREVIOLATION_RESPONSE]) -> int:
            pResponse.contents.value = self.dialog.on_share_violation.execute(ShellItem(psi.contents))
            return S_OK

        def OnTypeChange_Impl(self, pfd: IPointer[IFileDialog]) -> int:
            self.dialog.on_type_change.execute()
            return S_OK

        def OnOverwrite_Impl(self, pfd: IPointer[IFileDialog], psi: IPointer[IShellItem], pResponse: IPointer[FDE_OVERWRITE_RESPONSE]) -> int:
            pResponse.contents.value = self.dialog.on_overwrite.execute(ShellItem(psi.contents))
            return S_OK
    
    file_dialog: IFileDialog | None
    events: _FileDialogEvents
    on_file_ok: MultiEvent
    on_folder_changing: MultiEvent
    on_folder_change: MultiEvent
    on_selection_change: MultiEvent
    on_share_violation: SingleEvent
    on_type_change: MultiEvent
    on_overwrite: SingleEvent
    _hook_handle: int | None
    
    @property
    def options(self) -> int:
        options = FILEOPENDIALOGOPTIONS()
        hr = self.file_dialog.GetOptions(byref(options))
        if FAILED(hr):
            raise COMError(hr)
        return options.value
    
    @options.setter
    def options(self, options: int):
        hr = self.file_dialog.SetOptions(options)
        if FAILED(hr):
            raise COMError(hr)
    
    def __init__(self, options: int = 0):
        super().__init__()
        if self.DIALOG_CLSID is None:
            raise RuntimeError('Class variable "DIALOG_CLSID" is not specified.')
        self._hook_handle = None
        pfd = IFileDialog.NULL()
        hr = CoCreateInstance(
            self.DIALOG_CLSID, NULL, CLSCTX_INPROC_SERVER, 
            IFileDialog._iid_, byref(pfd))
        if FAILED(hr):
            raise COMError(hr)
        self.file_dialog = pfd.contents
        self.options = options
        self.events = self._FileDialogEvents(self)
        self.on_file_ok = MultiEvent()
        self.on_folder_changing = MultiEvent()
        self.on_folder_change = MultiEvent()
        self.on_selection_change = MultiEvent()
        self.on_share_violation = SingleEvent()
        self.on_type_change = MultiEvent()
        self.on_overwrite = SingleEvent()
        hr = self.file_dialog.Advise(self.events.ref(), byref(self.events.cookie))
        if FAILED(hr):
            raise COMError(hr)
    
    def _filedialog_hook(self, nCode: int, wParam: int, lParam: int) -> int:
        if nCode == HCBT_CREATEWND:
            window = Window.foreign(wParam)
            if window.class_name == '#32770':
                window.subclass(self._filedialog_subclass)
        return CallNextHookEx(NULL, nCode, wParam, lParam)
    
    def _filedialog_subclass(self, hwnd: int, msg: int, wParam: int, lParam: int) -> int | None:
        if msg == WM_INITDIALOG:
            result = DefSubclassProc(hwnd, msg, wParam, lParam)
            window = Window.foreign(hwnd)
            ole_window = IOleWindow.NULL()
            self.file_dialog.QueryInterface(IOleWindow._iid_, byref(ole_window))
            if ole_window:
                hwndFileDlg = HWND()
                ole_window.contents.GetWindow(byref(hwndFileDlg))
                if hwndFileDlg.value == hwnd:
                    self.value = hwnd
                    UnhookWindowsHookEx(self._hook_handle)
                    self._hook_handle = None
            ole_window.contents.Release()
            window.unsubclass(self._filedialog_subclass)
            return result
        return None
    
    def create(self, owner: int | HANDLE = NULL) -> bool:
        """
        Create the dialog.
        """
        hookProc = HOOKPROC(self._filedialog_hook)
        self._hook_handle = SetWindowsHookExW(WH_CBT, hookProc, NULL, GetCurrentThreadId())
        hr = self.file_dialog.Show(owner)
        if self._hook_handle is not None:
            UnhookWindowsHookEx(self._hook_handle)
            self._hook_handle = None
        if FAILED(hr):
            if hr == MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_CANCELLED):
                return False
            raise COMError(hr)
        return True
    
    def __del__(self):
        hr = self.file_dialog.Unadvise(self.events.cookie.value)
        if FAILED(hr):
            raise COMError(hr)
        self.file_dialog.Release()
    
    @property
    def result(self) -> ShellItem:
        psi = IShellItem.NULL()
        hr = self.file_dialog.GetResult(byref(psi))
        if FAILED(hr):
            raise COMError(hr)
        item = ShellItem(psi.contents)
        psi.contents.Release()
        return item
    
    @property
    def results(self) -> list[ShellItem]:
        if self.DIALOG_CLSID != CLSID_FileOpenDialog:
            raise RuntimeError('Dialog CLSID must be "CLSID_FileOpenDialog" for using this argument.')
        psia = IShellItemArray.NULL()
        file_dialog = IFileOpenDialog.NULL()
        hr = self.file_dialog.QueryInterface(
            IFileOpenDialog._iid_, byref(file_dialog))
        if FAILED(hr):
            raise COMError(hr)
        hr = file_dialog.contents.GetResults(byref(psia))
        if FAILED(hr):
            file_dialog.contents.Release()
            raise COMError(hr)
        number = DWORD()
        hr = psia.contents.GetCount()
        if FAILED(hr):
            psia.contents.Release()
            file_dialog.contents.Release()
            raise COMError(hr)
        array = []
        psi = IShellItem.NULL()
        for i in range(number.value):
            hr = psia.contents.GetItemAt(i, byref(psi))
            if FAILED(hr):
                psia.contents.Release()
                file_dialog.contents.Release()
                raise COMError(hr)
            array.append(ShellItem(psi.contents))
            psia.contents.Release()
        file_dialog.contents.Release()
        return array
    
    @property
    def selected_item(self) -> ShellItem:
        psi = IShellItem.NULL()
        hr = self.file_dialog.GetCurrentSelection(byref(psi))
        if FAILED(hr):
            raise COMError(hr)
        item = ShellItem(psi.contents)
        psi.contents.Release()
        return item
    
    @property
    def selected_items(self) -> list[ShellItem]:
        if self.DIALOG_CLSID != CLSID_FileOpenDialog:
            raise RuntimeError('Dialog CLSID must be "CLSID_FileOpenDialog" for using this argument.')
        psia = IShellItemArray.NULL()
        file_dialog = IFileOpenDialog.NULL()
        hr = self.file_dialog.QueryInterface(
            IFileOpenDialog._iid_, byref(file_dialog))
        if FAILED(hr):
            raise COMError(hr)
        hr = file_dialog.contents.GetSelectedItems(byref(psia))
        if FAILED(hr):
            file_dialog.contents.Release()
            raise COMError(hr)
        number = DWORD()
        hr = psia.contents.GetCount()
        if FAILED(hr):
            psia.contents.Release()
            file_dialog.contents.Release()
            raise COMError(hr)
        array = []
        psi = IShellItem.NULL()
        for i in range(number.value):
            hr = psia.contents.GetItemAt(i, byref(psi))
            if FAILED(hr):
                psia.contents.Release()
                file_dialog.contents.Release()
                raise COMError(hr)
            array.append(ShellItem(psi.contents))
            psia.contents.Release()
        file_dialog.contents.Release()
        return array
    
class FileOpenDialogEx(_FileDialogEx):
    """
    File Open Dialog (Extended Version).
    """
    DIALOG_CLSID = CLSID_FileOpenDialog
    
class FileSaveDialogEx(_FileDialogEx):
    """
    File Save Dialog (Extended Version).
    """
    DIALOG_CLSID = CLSID_FileSaveDialog