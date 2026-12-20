# COM TL imports
from win.com.comtl.object import *
from win.com.comtl.baseface import *
from win.com.comtl.enumerators import *

# COM OleIDL import
from win.com.oleidl import *

# WinAbs imports
from .core.io import *
from .core.handle import *
from .core.shell import *

# Windows Shell API
from win.shellapi import DragQueryFileW

# DataExchange HRESULTS
DV_E_TYMED = HRESULT(0x80040069).value
DV_E_DVASPECT = HRESULT(0x8004016B).value
DV_E_FORMATETC = HRESULT(0x80040064).value
STG_E_MEDIUMFULL = HRESULT(0x80030070).value

provider = WET_PROVIDER('WinAbs-DataExchange')

class FormatEtc(FORMATETC):
    # preinstalled formats dictionary
    CF_FORMATS: dict[int, str] = {
        CF_TEXT: 'Text',
        CF_BITMAP: 'Bitmap',
        CF_METAFILEPICT: 'Metafile',
        CF_SYLK: 'Sylk',
        CF_DIF: 'DIF',
        CF_TIFF: 'TIFF',
        CF_OEMTEXT: 'OEM Text',
        CF_DIB: 'DIB',
        CF_PALETTE: 'Palette',
        CF_PENDATA: 'Pen data',
        CF_RIFF: 'RIFF',
        CF_WAVE: 'Wave audio',
        CF_UNICODETEXT: 'Unicode text',
        CF_ENHMETAFILE: 'EMF',
        CF_HDROP: 'HDROP',
        CF_LOCALE: 'Locale',
        CF_DIBV5: 'DIB v5'
    }
    
    def __init__(self, format_or_name: str | int = None, aspect: int = DVASPECT_CONTENT, tymed: int = TYMED_HGLOBAL, lindex: int = -1):
        # if name != None, then set cfFormat to RegisterClipboardFormat result to retrieve/register format ID from name
        if format_or_name is not None:
            if isinstance(format_or_name, int):
                self.cfFormat = format_or_name
            else:
                format_or_name = create_unicode_buffer(format_or_name)
                self.cfFormat = RegisterClipboardFormatW(format_or_name)
        
        # dwAspect = standard DVASPECT_CONTENT
        self.dwAspect = aspect
        
        # tymed = standard TYMED_HGLOBAL, can be changed
        self.tymed = tymed
        
        # lindex = standard -1
        self.lindex = lindex
        
    def __str__(self) -> str:
        fmt = self.cfFormat
        
        # check preinstalled formats
        string = FormatEtc.CF_FORMATS.get(fmt)
        if string is not None:
            return string
        
        # programmaticaly get the registered clipboard format and return retrieved name
        buffer = create_unicode_buffer(256)
        GetClipboardFormatNameW(fmt, buffer, len(buffer))
        return buffer.value
        
    def __repr__(self) -> str:
        return f'<FormatEtc "{self}">'

class DataObject(IDataObject):
    """
    Class, representing wrapper around IDataObject.
    """
        
    class FormatEtcEnumerator(ValueEnumerator):
        _com_map_ = [(IEnumFORMATETC, IEnumFORMATETC.virtual_table)]
        _interface_ = IEnumFORMATETC
        _type_ = FORMATETC
    
    def get(self, format_etc: FORMATETC):
        """
        Get the GlobalIO/StreamIO/io.IOBase/Bitmap from FormatEtc.
        """
        
        # save the previous TYMED, starting from TYMED_HGLOBAL
        tymed = format_etc.tymed
        if tymed == TYMED_NULL: # auto-get
            format_etc.tymed = TYMED_HGLOBAL
            
            # optimization for holding pointer to FORMATETC
            pformatetc = format_etc.ref()
            
            # test the FORMATETC
            hr = self.QueryGetData(pformatetc)
            
            if FAILED(hr): # HRESULT is failed
                if hr == DV_E_TYMED: # invalid TYMED
                    # now try TYMED_ISTREAM
                    format_etc.tymed = TYMED_ISTREAM
                    hr = self.QueryGetData(pformatetc)
                    
                    if FAILED(hr):
                        if hr == DV_E_TYMED: # invalid TYMED
                            # now try TYMED_FILE
                            format_etc.tymed = TYMED_FILE
                            hr = self.QueryGetData(pformatetc)
                            
                            if FAILED(hr):
                                if hr == DV_E_TYMED: # invalid TYMED
                                    # now try TYMED_GDI
                                    format_etc.tymed = TYMED_GDI
                                    hr = self.QueryGetData(pformatetc)
                                    if FAILED(hr): raise COMError(hr) # last TYMED failed, throw COM exception
                                else: # other HRESULT
                                    raise COMError(hr)
                        else: # other HRESULT
                            raise COMError(hr)
                else: # other HRESULT
                    raise COMError(hr)
        else:
            # test the FORMATETC
            hr = self.QueryGetData(pformatetc)
            
            if FAILED(hr): # HRESULT is failed
                raise COMError(hr)
        
        # initialize STGMEDIUM by our TYMED
        stg = STGMEDIUM()
        stg.tymed = format_etc.tymed
        
        # get data to STGMEDIUM
        hr = self.GetData(pformatetc, stg.ref())
        if FAILED(hr): raise COMError(hr)
        
        # dispatcherize TYMED to various wrappers
        if format_etc.tymed == TYMED_HGLOBAL:
            # GlobalIO - wrapper around HGLOBAL handle
            result = GlobalIO(stg.hGlobal).owning()
        elif format_etc.tymed == TYMED_ISTREAM:
            # StreamIO - wrapper around IStream interface
            result = StreamIO(stg.pstm.contents) # this calls pstm->AddRef
            stg.pstm.contents.Release() # refcount 2 -> refcount 1
        elif format_etc.tymed == TYMED_FILE:
            # open the file name as standard file system file, in rb+ mode
            result = open(stg.lpszFileName.value, 'rb+')
            CoTaskMemFree(stg.lpszFileName) # free the file name manually
        elif format_etc.tymed == TYMED_GDI:
            # convert the HBITMAP to GDI Bitmap wrapper
            result = Bitmap(stg.hBitmap)

        # restore the saved TYMED
        format_etc.tymed = tymed
        return result
    
    @property
    def formats(self) -> tuple[FormatEtc, ...]:
        pEnumerator = IEnumFORMATETC.NULL()
        hr = self.EnumFormatEtc(DATADIR_GET, byref(pEnumerator))
        if FAILED(hr): raise COMError(hr)
        return tuple(TL_ITERATOR[FormatEtc](pEnumerator))
    
    def try_format(self, format_etc: FormatEtc) -> bool:
        """
        Try FormatEtc on data object.
        """
        hr = self.QueryGetData(format_etc.ref())
        return hr == S_OK
    
    def EnumFormatEtc_Impl(self, dwDirection: int, ppenumFormatEtc: IDoublePtr[IEnumFORMATETC]) -> int: 
        if not ppenumFormatEtc:
            self.dbg_trace(provider, 'ppenumFormatEtc == NULL E_POINTER')
            return E_POINTER
        if dwDirection == DATADIR_GET:
            enumerator = self.FormatEtcEnumerator(self.get_formats())
            TlWritePointerToPpv(ppenumFormatEtc, enumerator.ref())
        else:
            self.dbg_trace(provider, 'dwDirection!=DATADIR_GET E_INVALIDARG')
            return E_INVALIDARG
        self.dbg_trace(provider, 'S_OK')
        return S_OK
    
    def GetCanonicalFormatEtc_Impl(self, pformatetcIn: IPointer[FORMATETC], pformatetcOut: IPointer[FORMATETC]) -> int: 
        if not pformatetcOut: 
            self.dbg_trace(provider, 'pformatetcOut==NULL E_POINTER')
            return E_POINTER
        pformatetcOut.contents.ptd = NULL
        self.dbg_trace(provider, 'pformatetc->ptd=NULL E_NOTIMPL')
        return E_NOTIMPL
    
    def DAdvise_Impl(self, pformatetc: IPointer[FORMATETC], advf: int, pAdvSink: IPointer[IAdviseSink], pdwConnection: PDWORD) -> int: 
        if not pdwConnection: 
            self.dbg_trace(provider, 'pdwConnection==NULL E_POINTER')
            return E_POINTER
        pdwConnection.contents.value = 0
        self.dbg_trace(provider, '*pdwConnection=0 E_NOTIMPL')
        return E_NOTIMPL

    def DUnadvise_Impl(self, dwConnection: int) -> int: 
        self.dbg_trace(provider, 'E_NOTIMPL')
        return E_NOTIMPL

    def EnumDAdvise_Impl(self, ppenumAdvise: IDoublePtr[IEnumSTATDATA]) -> int: 
        if not ppenumAdvise: 
            self.dbg_trace(provider, 'ppenumAdvise==NULL E_POINTER')
            return E_POINTER
        TlWritePvToPpv(ppenumAdvise, 0)
        self.dbg_trace(provider, '*ppenumAdvise=NULL E_NOTIMPL')
        return E_NOTIMPL
    
    def SetData_Impl(self, pformatetc: IPointer[FORMATETC], pmedium: IPointer[STGMEDIUM], fRelease: int) -> int: 
        if not pformatetc:
            self.dbg_trace(provider, 'pformatetc==NULL E_POINTER')
            return E_POINTER
        if not pmedium:
            self.dbg_trace(provider, 'pmedium==NULL E_POINTER')
            return E_POINTER
        result = self.on_set_data(i_cast_value(pformatetc, FormatEtc), pmedium.contents, fRelease != 0)
        self.dbg_trace(provider, f'HR {hex(result & MAXDWORD)}')
        return result
    
    def QueryGetData_Impl(self, pformatetc: IPointer[FORMATETC]) -> int: 
        if not pformatetc:
            self.dbg_trace(provider, 'pformatetc==NULL E_POINTER')
            return E_POINTER
        format_etc_in = pformatetc.contents
        for format_etc in self.get_formats():
            if hash(format_etc) == hash(format_etc_in):
                self.dbg_trace(provider, 'S_OK')
                return S_OK
        self.dbg_trace(provider, 'DV_E_FORMATETC')
        return DV_E_FORMATETC
    
    def GetData_Impl(self, pformatetcIn: IPointer[FORMATETC], pmedium: IPointer[STGMEDIUM]) -> int:
        if not pmedium:
            self.dbg_trace(provider, 'pmedium==NULL E_POINTER')
            return E_POINTER
        hr = self.QueryGetData_Impl(pformatetcIn)
        if hr != S_OK:
            return hr
        result = self.on_get_data(i_cast_value(pformatetcIn, FormatEtc), pmedium.contents, False)
        self.dbg_trace(provider, f'HR {hex(result & MAXDWORD)}')
        return result

    def GetDataHere_Impl(self, pformatetc: IPointer[FORMATETC], pmedium: IPointer[STGMEDIUM]) -> int: 
        if not pmedium: 
            self.dbg_trace(provider, 'pmedium==NULL E_POINTER')
            return E_POINTER
        hr = self.QueryGetData_Impl(pformatetc)
        if hr != S_OK:
            return hr
        result = self.on_get_data(i_cast_value(pformatetc, FormatEtc), pmedium.contents, True)
        self.dbg_trace(provider, f'HR {hex(result & MAXDWORD)}')
        return result
    
    def get_formats(self) -> list[FormatEtc]:
        return []
    
    def on_set_data(self, format_etc: FormatEtc, medium: STGMEDIUM, release: bool) -> int:
        return E_NOTIMPL
    
    def on_get_data(self, format_etc: FormatEtc, medium: STGMEDIUM, direct: bool) -> int:
        return E_NOTIMPL
    
    AddRef_Impl = CComObject.AddRef_Impl
    Release_Impl = CComObject.Release_Impl
    QueryInterface_Impl = CComObject.QueryInterface_Impl
    dbg_trace = CComObject.dbg_trace
    Cleanup = CComObject.Cleanup
    
    _mta_ = True
    _com_map_ = [(IDataObject, IDataObject.virtual_table)]
    
    def setup(self):
        CUnknown.__init__(self)
        CComObject.InitComObject(self)
        self.implement_interface(IDataObject)
        
    @property
    def file(self) -> str:
        return self.files[0]
        
    @property
    def files(self) -> list[str]:
        memory: GlobalIO = self.get(FormatEtc(CF_HDROP))
        count = DragQueryFileW(memory.handle, -1, NULL, 0)
        paths = []
        for i in range(count):
            length = DragQueryFileW(memory.handle, i, NULL, 0)
            if length > 0:
                path = create_unicode_buffer(length + 1)
                DragQueryFileW(memory.handle, i, path, length + 1)
                paths.append(path.value)
        return paths
    
    @property
    def shell_item(self) -> ShellItem:
        return ShellItem.from_dataobject(self)[0]
    
    @property
    def shell_items(self) -> list[ShellItem]:
        return ShellItem.from_dataobject(self)

@kernel32.foreign(UINT)
def GetOEMCP() -> int: ...

class COMDataObjectForText(DataObject):
    def __init__(self, text: str):
        self.supported_formats = [
            FormatEtc(CF_TEXT), 
            FormatEtc(CF_UNICODETEXT),
            FormatEtc(CF_OEMTEXT)]
        self.text = text
        
        self.setup()
        
    def on_get_data(self, format_etc: FormatEtc, medium: STGMEDIUM, direct: bool) -> int:
        if not (format_etc.tymed & TYMED_HGLOBAL):
            return DV_E_TYMED
        
        medium.tymed = TYMED_HGLOBAL
        
        if format_etc.cfFormat == CF_TEXT:
            buffer = self.text.encode('ascii', errors='replace')
        elif format_etc.cfFormat == CF_UNICODETEXT:
            buffer = bytes(create_unicode_buffer(self.text))
        elif format_etc.cfFormat == CF_OEMTEXT:
            try:
                buffer = self.text.encode(str(GetOEMCP()), errors='replace')
            except LookupError:
                buffer = self.text.encode('437', errors='replace')
        else:
            return DV_E_FORMATETC
        
        if direct:
            data = GlobalIO(medium.hGlobal)
        else:
            data = GlobalIO.allocate(len(buffer)+1, GMEM_ZEROINIT | GMEM_MOVEABLE).owning(False)
        
        data.write(buffer)
        data.unlock()
        
        medium.hGlobal = data.handle
        
        return S_OK
    
    def get_formats(self) -> list[FormatEtc]:
        return self.supported_formats