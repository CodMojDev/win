from win import cpreproc
if cpreproc.ifndef("GDIPVER"):
    cpreproc.define("GDIPVER", 0x0100)

from win.gdiplustypes import *
from win.gdiplusenums import *
from .handle import *
from win.com.comdefbase import *
from win.defbase_errordef import *
from win.gdiplusinit import *
from .io import *
from win.com.comtl.streams import *
from win.gdipluscolormatrix import *
from win.gdipluspixelformats import *
from win.gdiplusimaging import *
from win.gdiplusmetaheader import *

gdiplus = get_win_library('gdiplus.dll')

LPGPGFX = PVOID
LPGPBMP = PVOID
LPGPFONT = PVOID
LPGPICON = PVOID
LPGPFONTFAMILY = PVOID
LPGPFONTCOLLECTION = PVOID
LPGPPEN = PVOID
LPGPBRUSH = PVOID
LPGPCUSTOMLINECAP = PVOID
LPGPMATRIX = PVOID
LPGPIMAGE = PVOID
LPGPADJUSTABLEARROWCAP = PVOID
LPGPPATH = PVOID
LPGPSTRINGFORMAT = PVOID
LPGPBITMAP = PVOID
LPGPIMAGEATTRIBUTES = PVOID
LPGPPATHGRADIENT = PVOID
LPGPLINEGRADIENT = PVOID
LPGPTEXTURE = PVOID
LPGPMETAFILE = PVOID
LPGPREGION = PVOID
LPGPABORT = PVOID
LPGPEFFECT = PVOID

GPSTATUS = DWORD

@gdiplus.foreign(GPSTATUS, HDC, PTR(LPGPGFX))
def GdipCreateFromHDC(hdc: int | HANDLE, graphics: IPointer[LPGPGFX]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX)
def GdipDeleteGraphics(graphics: LPGPGFX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, HDC, PTR(LPGPFONT))
def GdipCreateFontFromDC(hdc: int | HANDLE, font: IPointer[LPGPFONT]) -> int: ...

@gdiplus.foreign(GPSTATUS, HDC, LPLOGFONTW, PTR(LPGPFONT))
def GdipCreateFontFromLogfontW(hdc: int | HANDLE, logfont: IPointer[LOGFONTW], font: IPointer[LPGPFONT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, PTR(LPGPFONT))
def GdipCloneFont(font: LPGPFONT | int, cloneFont: IPointer[LPGPFONT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT)
def GdipDeleteFont(font: LPGPFONT | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, LPFLOAT)
def GdipGetFontSize(font: LPGPFONT | int, size: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, PINT)
def GdipGetFontStyle(font: LPGPFONT | int, style: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, PTR(Unit))
def GdipGetFontUnit(font: LPGPFONT | int, unit: IPointer[Unit]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, FLOAT, PFLOAT)
def GdipGetFontHeightGivenDPI(font: LPGPFONT | int, dpi: float, height: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, LPGPGFX, PFLOAT)
def GdipGetFontHeight(font: LPGPFONT | int, graphics: LPGPGFX | int, height: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, LPGPGFX, LPLOGFONTW)
def GdipGetLogFontW(font: LPGPFONT | int, graphics: LPGPGFX | int, logfont: IPointer[LOGFONTW]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONTFAMILY)
def GdipDeleteFontFamily(fontFamily: LPGPFONTFAMILY | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, PTR(LPGPFONT))
def GdipCloneFontFamily(FontFamily: LPGPFONTFAMILY | int, clonedFontFamily: IPointer[LPGPFONTFAMILY]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPFONT))
def GdipGetGenericFontFamilySansSerif(nativeFamily: IPointer[LPGPFONTFAMILY]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPFONT))
def GdipGetGenericFontFamilySerif(nativeFamily: IPointer[LPGPFONTFAMILY]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPFONT))
def GdipGetGenericFontFamilyMonospace(nativeFamily: IPointer[LPGPFONTFAMILY]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONT, PTR(LPGPFONTFAMILY))
def GdipGetFamily(font: LPGPFONT | int, family: IPointer[LPGPFONTFAMILY]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONTFAMILY, FLOAT, INT, Unit, PTR(LPGPFONT))
def GdipCreateFont(family: LPGPFONTFAMILY | int, emSize: float, style: int, unit: int, font: IPointer[LPGPFONT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONTCOLLECTION, PINT)
def GdipGetFontCollectionFamilyCount(fontCollection: LPGPFONTCOLLECTION | int, numFound: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONTCOLLECTION, INT, PTR(LPGPFONTFAMILY), PINT)
def GdipGetFontCollectionFamilyList(fontCollection: LPGPFONTCOLLECTION | int, numSought: int, gpfamilies: IPointer[LPGPFONTCOLLECTION], numFound: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPFONTCOLLECTION))
def GdipDeletePrivateFontCollection(fontCollection: IPointer[LPGPFONTCOLLECTION]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONTCOLLECTION, LPWSTR)
def GdipPrivateAddFontFile(fontCollection: LPGPFONTCOLLECTION | int, filename: WT_LPWSTR) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPFONTCOLLECTION, PVOID, INT)
def GdipPrivateAddMemoryFont(fontCollection: LPGPFONTCOLLECTION | int, memory: WT_ADDRLIKE, length: int) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPFONTCOLLECTION))
def GdipNewInstalledFontCollection(fontCollection: IPointer[LPGPFONTCOLLECTION]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPFONTCOLLECTION))
def GdipNewPrivateFontCollection(fontCollection: IPointer[LPGPFONTCOLLECTION]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN)
def GdipDeletePen(pen: LPGPPEN | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(LPGPPEN))
def GdipClonePen(pen: LPGPPEN | int, clonepen: IPointer[LPGPPEN]) -> int: ...

@gdiplus.foreign(GPSTATUS, DWORD, FLOAT, Unit, PTR(LPGPPEN))
def GdipCreatePen1(color: int, width: float, unit: int, pen: IPointer[LPGPPEN]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPBRUSH, FLOAT, Unit, PTR(LPGPPEN))
def GdipCreatePen2(brush: LPGPBRUSH | int, width: float, unit: int, pen: IPointer[LPGPPEN]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, FLOAT)
def GdipSetPenWidth(pen: LPGPPEN | int, width: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PFLOAT)
def GdipGetPenWidth(pen: LPGPPEN | int, width: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, Unit)
def GdipSetPenUnit(pen: LPGPPEN | int, unit: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(Unit))
def GdipGetPenUnit(pen: LPGPPEN | int, unit: IPointer[Unit]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LineCap, LineCap, DashCap)
def GdipSetPenLineCap197819(pen: LPGPPEN | int, startCap: int, endCap: int, dashCap: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LineCap)
def GdipSetPenStartCap(pen: LPGPPEN | int, startCap: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LineCap)
def GdipSetPenEndCap(pen: LPGPPEN | int, endCap: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, DashCap)
def GdipSetPenDashCap197819(pen: LPGPPEN | int, dashCap: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(LineCap))
def GdipGetPenStartCap(pen: LPGPPEN | int, startCap: IPointer[LineCap]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(LineCap))
def GdipGetPenEndCap(pen: LPGPPEN | int, endCap: IPointer[LineCap]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(DashCap))
def GdipGetPenDashCap197819(pen: LPGPPEN | int, dashCap: IPointer[DashCap]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LineJoin)
def GdipSetPenLineJoin(pen: LPGPPEN | int, lineJoin: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(LineJoin))
def GdipGetPenLineJoin(pen: LPGPPEN | int, lineJoin: IPointer[LineJoin]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LPGPCUSTOMLINECAP)
def GdipSetPenCustomStartCap(pen: LPGPPEN | int, customCap: LPGPCUSTOMLINECAP | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(LPGPCUSTOMLINECAP))
def GdipGetPenCustomStartCap(pen: LPGPPEN | int, customCap: IPointer[LPGPCUSTOMLINECAP]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LPGPCUSTOMLINECAP)
def GdipSetPenCustomEndCap(pen: LPGPPEN | int, customCap: LPGPCUSTOMLINECAP | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(LPGPCUSTOMLINECAP))
def GdipGetPenCustomEndCap(pen: LPGPPEN | int, customCap: IPointer[LPGPCUSTOMLINECAP]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, FLOAT)
def GdipSetPenMiterLimit(pen: LPGPPEN | int, miterLimit: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PFLOAT)
def GdipGetPenMiterLimit(pen: LPGPPEN | int, miterLimit: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PenAlignment)
def GdipSetPenMode(pen: LPGPPEN | int, penMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(PenAlignment))
def GdipGetPenMode(pen: LPGPPEN | int, penMode: IPointer[PenAlignment]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LPGPMATRIX)
def GdipSetPenTransform(pen: LPGPPEN | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LPGPMATRIX)
def GdipGetPenTransform(pen: LPGPPEN | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN)
def GdipResetPenTransform(pen: LPGPPEN | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LPGPMATRIX, MatrixOrder)
def GdipMultiplyPenTransform(pen: LPGPPEN | int, matrix: LPGPMATRIX | int, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, FLOAT, FLOAT, MatrixOrder)
def GdipTranslatePenTransform(pen: LPGPPEN | int, dx: float, dy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, FLOAT, FLOAT, MatrixOrder)
def GdipScalePenTransform(pen: LPGPPEN | int, sx: float, sy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, FLOAT, MatrixOrder)
def GdipRotatePenTransform(pen: LPGPPEN | int, angle: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, DWORD)
def GdipSetPenColor(pen: LPGPPEN | int, argb: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PDWORD)
def GdipGetPenColor(pen: LPGPPEN | int, argb: IPointer[DWORD]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, LPGPBRUSH)
def GdipSetPenBrushFill(pen: LPGPPEN | int, brush: LPGPBRUSH | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(LPGPBRUSH))
def GdipGetPenBrushFill(pen: LPGPPEN | int, brush: IPointer[LPGPBRUSH]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(PenType))
def GdipGetPenFillType(pen: LPGPPEN | int, type: IPointer[PenType]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PTR(DashStyle))
def GdipGetPenDashStyle(pen: LPGPPEN | int, dashstyle: IPointer[DashStyle]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, DashStyle)
def GdipSetPenDashStyle(pen: LPGPPEN | int, dashstyle: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PFLOAT)
def GdipGetPenDashOffset(pen: LPGPPEN | int, offset: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, FLOAT)
def GdipSetPenDashOffset(pen: LPGPPEN | int, offset: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PINT)
def GdipGetPenDashCount(pen: LPGPPEN | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PFLOAT, INT)
def GdipSetPenDashArray(pen: LPGPPEN | int, dash: IPointer[FLOAT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PFLOAT, INT)
def GdipGetPenDashArray(pen: LPGPPEN | int, dash: IPointer[FLOAT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PINT)
def GdipGetPenCompoundCount(pen: LPGPPEN | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PFLOAT, INT)
def GdipSetPenCompoundArray(pen: LPGPPEN | int, dash: IPointer[FLOAT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPEN, PFLOAT, INT)
def GdipGetPenCompoundArray(pen: LPGPPEN | int, dash: IPointer[FLOAT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATH, LPGPPATH, LineCap, FLOAT, PTR(LPGPCUSTOMLINECAP))
def GdipCreateCustomLineCap(fillPath: LPGPPATH | int, strokePath: LPGPPATH | int, baseCap: int, baseInset: float, customCap: IPointer[LPGPCUSTOMLINECAP]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP)
def GdipDeleteCustomLineCap(customCap: LPGPCUSTOMLINECAP | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, PTR(LPGPCUSTOMLINECAP))
def GdipCloneCustomLineCap(customCap: LPGPCUSTOMLINECAP | int, clonedCap: IPointer[LPGPCUSTOMLINECAP]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, PTR(CustomLineCapType))
def GdipGetCustomLineCapType(customCap: LPGPCUSTOMLINECAP | int, capType: IPointer[CustomLineCapType]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, LineCap, LineCap)
def GdipSetCustomLineCapStrokeCaps(customCap: LPGPCUSTOMLINECAP | int, startCap: int, endCap: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, PTR(LineCap), PTR(LineCap))
def GdipGetCustomLineCapStrokeCaps(customCap: LPGPCUSTOMLINECAP | int, startCap: IPointer[LineCap], endCap: IPointer[LineCap]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, LineJoin)
def GdipSetCustomLineCapStrokeJoin(customCap: LPGPCUSTOMLINECAP | int, lineJoin: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, PTR(LineJoin))
def GdipGetCustomLineCapStrokeJoin(customCap: LPGPCUSTOMLINECAP | int, lineJoin: IPointer[LineJoin]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, LineCap)
def GdipSetCustomLineCapBaseCap(customCap: LPGPCUSTOMLINECAP | int, baseCap: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, PTR(LineCap))
def GdipGetCustomLineCapBaseCap(customCap: LPGPCUSTOMLINECAP | int, baseCap: IPointer[LineCap]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, FLOAT)
def GdipSetCustomLineCapBaseInset(customCap: LPGPCUSTOMLINECAP | int, inset: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, PFLOAT)
def GdipGetCustomLineCapBaseInset(customCap: LPGPCUSTOMLINECAP | int, inset: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, FLOAT)
def GdipSetCustomLineCapWidthScale(customCap: LPGPCUSTOMLINECAP | int, widthScale: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPCUSTOMLINECAP, PFLOAT)
def GdipGetCustomLineCapWidthScale(customCap: LPGPCUSTOMLINECAP | int, widthScale: IPointer[FLOAT]) -> int: ...

# *****
@gdiplus.foreign(GPSTATUS, LPGPGFX, LPWSTR, INT, LPGPFONT, PTR(RectF), LPGPSTRINGFORMAT, LPGPBRUSH)
def GdipDrawString(graphics: LPGPGFX | int, string: WT_LPWSTR, length: int, font: LPGPFONT | int, layoutRect: IPointer[RectF], stringFormat: LPGPSTRINGFORMAT | int, brush: LPGPBRUSH | int) -> int: ...

# SolidFill
@gdiplus.foreign(GPSTATUS, LPGPBRUSH)
def GdipDeleteBrush(brush: LPGPBRUSH | int) -> int: ...

@gdiplus.foreign(GPSTATUS, DWORD, PTR(LPGPBRUSH))
def GdipCreateSolidFill(color: int, brush: IPointer[LPGPBRUSH]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPBRUSH, DWORD)
def GdipSetSolidFillColor(brush: LPGPBRUSH | int, color: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPBRUSH, PDWORD)
def GdipGetSolidFillColor(brush: LPGPBRUSH | int, color: IPointer[DWORD]) -> int: ...

# StringFormat
@gdiplus.foreign(GPSTATUS, INT, LANGID, PTR(LPGPSTRINGFORMAT))
def GdipCreateStringFormat(formatAttributes: int, language: int, format: IPointer[LPGPSTRINGFORMAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPSTRINGFORMAT))
def GdipStringFormatGetGenericDefault(format: IPointer[LPGPSTRINGFORMAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPSTRINGFORMAT))
def GdipStringFormatGetGenericTypographic(format: IPointer[LPGPSTRINGFORMAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(LPGPSTRINGFORMAT))
def GdipDeleteStringFormat(format: int | LPGPSTRINGFORMAT) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PTR(LPGPSTRINGFORMAT))
def GdipCloneStringFormat(format: int | LPGPSTRINGFORMAT, newFormat: IPointer[LPGPSTRINGFORMAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, INT)
def GdipSetStringFormatFlags(format: int | LPGPSTRINGFORMAT, flags: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PINT)
def GdipGetStringFormatFlags(format: int | LPGPSTRINGFORMAT, flags: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, StringAlignment)
def GdipSetStringFormatAlign(format: int | LPGPSTRINGFORMAT, align: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PTR(StringAlignment))
def GdipGetStringFormatAlign(format: int | LPGPSTRINGFORMAT, align: IPointer[StringAlignment]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, StringAlignment)
def GdipSetStringFormatLineAlign(format: int | LPGPSTRINGFORMAT, align: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PTR(StringAlignment))
def GdipGetStringFormatLineAlign(format: int | LPGPSTRINGFORMAT, align: IPointer[StringAlignment]) -> int: ...


@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, StringTrimming)
def GdipSetStringFormatTrimming(format: int | LPGPSTRINGFORMAT, trimming: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PTR(StringTrimming))
def GdipGetStringFormatTrimming(format: int | LPGPSTRINGFORMAT, trimming: IPointer[StringTrimming]) -> int: ...


@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, INT)
def GdipSetStringFormatHotkeyPrefix(format: int | LPGPSTRINGFORMAT, hotkeyPrefix: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PTR(INT))
def GdipGetStringFormatHotkeyPrefix(format: int | LPGPSTRINGFORMAT, hotkeyPrefix: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, FLOAT, INT, PFLOAT)
def GdipSetStringFormatTabStops(format: int | LPGPSTRINGFORMAT, firstTabOffset: float, count: int, tabStops: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, INT, PFLOAT, PFLOAT)
def GdipGetStringFormatTabStops(format: int | LPGPSTRINGFORMAT, count: int, firstTabOffset: IPointer[FLOAT], tabStops: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PINT)
def GdipGetStringFormatTabStopCount(format: int | LPGPSTRINGFORMAT, count: IPointer[int]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, LANGID, StringDigitSubstitute)
def GdipSetStringFormatDigitSubstitution(format: int | LPGPSTRINGFORMAT, language: int, substitute: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PTR(LANGID), PTR(StringDigitSubstitute))
def GdipGetStringFormatDigitSubstitution(format: int | LPGPSTRINGFORMAT, language: IPointer[LANGID], substitute: IPointer[StringDigitSubstitute]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, PTR(INT))
def GdipGetStringFormatMeasurableCharacterRangeCount(format: int | LPGPSTRINGFORMAT, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPSTRINGFORMAT, INT, PTR(CharacterRange))
def GdipSetStringFormatMeasurableCharacterRanges(format: int | LPGPSTRINGFORMAT, rangeCount: int, ranges: IPointer[CharacterRange]) -> int: ...

# Brush

@gdiplus.foreign(GPSTATUS, LPGPBRUSH, PTR(LPGPBRUSH))
def GdipCloneBrush(brush: LPGPBRUSH | int, cloneBrush: IPointer[LPGPBRUSH]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPBRUSH)
def GdipDeleteBrush(brush: LPGPBRUSH | int) -> int: ...

BrushTypeSolidColor     = 0
BrushTypeHatchFill      = 1
BrushTypeTextureFill    = 2
BrushTypePathGradient   = 3
BrushTypeLinearGradient = 4

@gdiplus.foreign(GPSTATUS, LPGPBRUSH, PTR(BrushType))
def GdipGetBrushType(brush: LPGPBRUSH | int, type: IPointer[BrushType]) -> int: ...

# Graphics

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, REAL, REAL, REAL, REAL)
def GdipFillRectangle(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: int, y: int, width: int, height: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, CompositingMode)
def GdipSetCompositingMode(graphics: LPGPGFX | int, compositingMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(CompositingMode))
def GdipGetCompositingMode(graphics: LPGPGFX | int, compositingMode: IPointer[CompositingMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, INT, INT)
def GdipSetRenderingOrigin(graphics: LPGPGFX | int, x: int, y: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PINT, PINT)
def GdipGetRenderingOrigin(graphics: LPGPGFX | int, x: IPointer[INT], y: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, CompositingQuality)
def GdipSetCompositingQuality(graphics: LPGPGFX | int, compositingQuality: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(CompositingQuality))
def GdipGetCompositingQuality(graphics: LPGPGFX | int, compositingQuality: IPointer[CompositingQuality]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(SmoothingMode))
def GdipGetSmoothingMode(graphics: LPGPGFX | int, smoothingMode: IPointer[SmoothingMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, SmoothingMode)
def GdipSetSmoothingMode(graphics: LPGPGFX | int, smoothingMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PixelOffsetMode)
def GdipSetPixelOffsetMode(graphics: LPGPGFX | int, pixelOffsetMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(PixelOffsetMode))
def GdipGetPixelOffsetMode(graphics: LPGPGFX | int, pixelOffsetMode: IPointer[PixelOffsetMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, TextRenderingHint)
def GdipSetTextRenderingHint(graphics: LPGPGFX | int, mode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(TextRenderingHint))
def GdipGetTextRenderingHint(graphics: LPGPGFX | int, mode: IPointer[TextRenderingHint]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, UINT)
def GdipSetTextContrast(graphics: LPGPGFX | int, contrast: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(UINT))
def GdipGetTextContrast(graphics: LPGPGFX | int, contrast: IPointer[UINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, InterpolationMode)
def GdipSetInterpolationMode(graphics: LPGPGFX | int, interpolationMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(InterpolationMode))
def GdipGetInterpolationMode(graphics: LPGPGFX | int, interpolationMode: IPointer[InterpolationMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMATRIX)
def GdipSetWorldTransform(graphics: LPGPGFX | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX)
def GdipResetWorldTransform(graphics: LPGPGFX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, MatrixOrder)
def GdipMultiplyWorldTransform(graphics: LPGPGFX | int, matrix: LPGPMATRIX | int, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, FLOAT, FLOAT, MatrixOrder)
def GdipTranslateWorldTransform(graphics: LPGPGFX | int, dx: float, dy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, FLOAT, FLOAT, MatrixOrder)
def GdipScaleWorldTransform(graphics: LPGPGFX | int, sx: float, sy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMATRIX)
def GdipGetWorldTransform(graphics: LPGPGFX | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX)
def GdipResetPageTransform(graphics: LPGPGFX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(FLOAT))
def GdipGetDpiX(graphics: LPGPGFX | int, dpi: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(FLOAT))
def GdipGetDpiY(graphics: LPGPGFX | int, dpi: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, DWORD)
def GdipGraphicsClear(graphics: LPGPGFX | int, color: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, FLOAT, FLOAT)
def GdipDrawImage(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: float, y: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, INT, INT)
def GdipDrawImageI(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: int, y: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, FLOAT, FLOAT, FLOAT, FLOAT)
def GdipDrawImageRect(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, FLOAT, FLOAT, FLOAT, FLOAT, FLOAT, FLOAT, FLOAT, FLOAT, Unit, LPGPIMAGEATTRIBUTES, DrawImageAbort, PVOID)
def GdipDrawImageRectRect(graphics: LPGPGFX | int, image: LPGPIMAGE | int, dstx: float, dsty: float, dstwidth: float, dstheight: float, srcx: float, srcy: float, srcwidth: float, srcheight: float, srcUnit: int, imageAttributes: LPGPIMAGEATTRIBUTES | int, callback: FARPROC, callbackData: WT_ADDRLIKE) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, REAL, REAL, REAL, REAL)
def GdipDrawEllipse(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, REAL, REAL, REAL, REAL)
def GdipFillEllipse(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PixelOffsetMode)
def GdipSetPixelOffsetMode(graphics: LPGPGFX | int, pixelOffsetMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(PixelOffsetMode))
def GdipGetPixelOffsetMode(graphics: LPGPGFX | int, pixelOffsetMode: IPointer[PixelOffsetMode]) -> int: ...

# Image
@gdiplus.foreign(GPSTATUS, LPSTREAM, PTR(LPGPIMAGE))
def GdipLoadImageFromStream(stream: IPointer[IStream], image: IPointer[LPGPIMAGE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPWSTR, PTR(LPGPIMAGE))
def GdipLoadImageFromFile(filename: WT_LPWSTR, image: IPointer[LPGPIMAGE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, PTR(LPGPIMAGE))
def GdipCloneImage(image: LPGPIMAGE | int, cloneImage: IPointer[LPGPIMAGE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE)
def GdipDisposeImage(image: LPGPIMAGE | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, PUINT)
def GdipGetImageWidth(image: LPGPIMAGE | int, width: IPointer[UINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, PUINT)
def GdipGetImageHeight(image: LPGPIMAGE | int, height: IPointer[UINT]) -> int: ...

# Bitmap
@gdiplus.foreign(GPSTATUS, HBITMAP, HPALETTE, PTR(LPGPBITMAP))
def GdipCreateBitmapFromHBITMAP(hbm: int, hpal: int, bitmap: IPointer[LPGPBITMAP]) -> int: ...

@gdiplus.foreign(GPSTATUS, HICON, PTR(LPGPBITMAP))
def GdipCreateBitmapFromHICON(hicon: int, bitmap: IPointer[LPGPBITMAP]) -> int: ...

@gdiplus.foreign(GPSTATUS, FLOAT, FLOAT, FLOAT, FLOAT, PixelFormat, LPGPBITMAP, PTR(LPGPBITMAP))
def GdipCloneBitmapArea(x: float, y: float, width: float, height: float, format: int, srcBitmap: LPGPBITMAP | int, dstBitmap: IPointer[LPGPBITMAP]) -> int: ...

# ImageAttributes
@gdiplus.foreign(GPSTATUS, PTR(LPGPIMAGEATTRIBUTES))
def GdipCreateImageAttributes(imageattr: IPointer[LPGPIMAGEATTRIBUTES]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGEATTRIBUTES, PTR(LPGPIMAGEATTRIBUTES))
def GdipCloneImageAttributes(imageattr: LPGPIMAGEATTRIBUTES | int, cloneImageattr: IPointer[LPGPIMAGEATTRIBUTES]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGEATTRIBUTES)
def GdipDisposeImageAttributes(imageattr: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGEATTRIBUTES, ColorAdjustType)
def GdipResetImageAttributes(imageattr: LPGPIMAGEATTRIBUTES | int, type: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGEATTRIBUTES, ColorAdjustType, BOOL, PTR(ColorMatrix), PTR(ColorMatrix), ColorMatrixFlags)
def GdipSetImageAttributesColorMatrix(imageattr: LPGPIMAGEATTRIBUTES | int, type: int, enableFlag: int, colorMatrix: IPointer[ColorMatrix], grayMatrix: IPointer[ColorMatrix], flags: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, FLOAT, FLOAT, FLOAT, FLOAT)
def GdipDrawRectangle(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: float, y: float, width: float, height: float) -> int: ...

# Text
@gdiplus.foreign(GPSTATUS, LPGPGFX, LPWSTR, INT, LPGPFONT, PTR(RectF), LPGPSTRINGFORMAT, PTR(RectF), PINT, PINT)
def GdipMeasureString(graphics: LPGPGFX | int, string: WT_LPWSTR, length: int, font: LPGPFONT | int, layoutRect: IPointer[RectF], stringFormat: LPGPSTRINGFORMAT | int, boundingBox: IPointer[RectF], codepointsFitted: IPointer[INT], linesFilled: IPointer[INT]) -> int: ...

# PathGradientBrush

@gdiplus.foreign(GPSTATUS, PTR(PointF), INT, WrapMode, PTR(LPGPPATHGRADIENT))
def GdipCreatePathGradient(points: IPointer[PointF], count: int, wrapMode: int, polyGradient: IPointer[LPGPPATHGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(POINT), INT, WrapMode, PTR(LPGPPATHGRADIENT))
def GdipCreatePathGradientI(points: IPointer[POINT], count: int, wrapMode: int, polyGradient: IPointer[LPGPPATHGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATH, PTR(LPGPPATHGRADIENT))
def GdipCreatePathGradientFromPath(path: LPGPPATH | int, polyGradient: IPointer[LPGPPATHGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(ARGB))
def GdipGetPathGradientCenterColor(brush: LPGPPATHGRADIENT | int, colors: IPointer[ARGB]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, ARGB)
def GdipSetPathGradientCenterColor(brush: LPGPPATHGRADIENT | int, colors: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(ARGB), PINT)
def GdipGetPathGradientSurroundColorsWithCount(brush: LPGPPATHGRADIENT | int, color: IPointer[ARGB], count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(ARGB), PINT)
def GdipSetPathGradientSurroundColorsWithCount(brush: LPGPPATHGRADIENT | int, color: IPointer[ARGB], count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, LPGPPATH)
def GdipGetPathGradientPath(brush: LPGPPATHGRADIENT | int, path: LPGPPATH | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, LPGPPATH)
def GdipSetPathGradientPath(brush: LPGPPATHGRADIENT | int, path: LPGPPATH | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(PointF))
def GdipGetPathGradientCenterPoint(brush: LPGPPATHGRADIENT | int, points: IPointer[PointF]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(POINT))
def GdipGetPathGradientCenterPointI(brush: LPGPPATHGRADIENT | int, points: IPointer[POINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(PointF))
def GdipSetPathGradientCenterPoint(brush: LPGPPATHGRADIENT | int, points: IPointer[PointF]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(POINT))
def GdipSetPathGradientCenterPointI(brush: LPGPPATHGRADIENT | int, points: IPointer[POINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(RectF))
def GdipGetPathGradientRect(brush: LPGPPATHGRADIENT | int, rect: IPointer[RectF]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(RECT))
def GdipGetPathGradientRectI(brush: LPGPPATHGRADIENT | int, rect: IPointer[RECT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PINT)
def GdipGetPathGradientPointCount(brush: LPGPPATHGRADIENT | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PINT)
def GdipGetPathGradientSurroundColorCount(brush: LPGPPATHGRADIENT | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, BOOL)
def GdipSetPathGradientGammaCorrection(brush: LPGPPATHGRADIENT | int, useGammaCorrection: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(BOOL))
def GdipGetPathGradientGammaCorrection(brush: LPGPPATHGRADIENT | int, useGammaCorrection: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PINT)
def GdipGetPathGradientBlendCount(brush: LPGPPATHGRADIENT | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(REAL), PTR(REAL), INT)
def GdipGetPathGradientBlend(brush: LPGPPATHGRADIENT | int, blend: IPointer[REAL], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(REAL), PTR(REAL), INT)
def GdipSetPathGradientBlend(brush: LPGPPATHGRADIENT | int, blend: IPointer[REAL], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PINT)
def GdipGetPathGradientPresetBlendCount(brush: LPGPPATHGRADIENT | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(ARGB), PTR(REAL), INT)
def GdipGetPathGradientPresetBlend(brush: LPGPPATHGRADIENT | int, blend: IPointer[ARGB], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(ARGB), PTR(REAL), INT)
def GdipSetPathGradientPresetBlend(brush: LPGPPATHGRADIENT | int, blend: IPointer[ARGB], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, REAL, REAL)
def GdipSetPathGradientSigmaBlend(brush: LPGPPATHGRADIENT | int, focus: float, scale: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, REAL, REAL)
def GdipSetPathGradientLinearBlend(brush: LPGPPATHGRADIENT | int, focus: float, scale: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(WrapMode))
def GdipGetPathGradientWrapMode(brush: LPGPPATHGRADIENT | int, wrapmode: IPointer[WrapMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, WrapMode)
def GdipSetPathGradientWrapMode(brush: LPGPPATHGRADIENT | int, wrapmode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, LPGPMATRIX)
def GdipGetPathGradientTransform(brush: LPGPPATHGRADIENT | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, LPGPMATRIX)
def GdipSetPathGradientTransform(brush: LPGPPATHGRADIENT | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT)
def GdipResetPathGradientTransform(brush: LPGPPATHGRADIENT | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, LPGPMATRIX, MatrixOrder)
def GdipMultiplyPathGradientTransform(brush: LPGPPATHGRADIENT | int, matrix: LPGPMATRIX | int, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, REAL, REAL, MatrixOrder)
def GdipTranslatePathGradientTransform(brush: LPGPPATHGRADIENT | int, dx: float, dy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, REAL, REAL, MatrixOrder)
def GdipScalePathGradientTransform(brush: LPGPPATHGRADIENT | int, sx: float, sy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, REAL, MatrixOrder)
def GdipRotatePathGradientTransform(brush: LPGPPATHGRADIENT | int, angle: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, PTR(REAL), PTR(REAL))
def GdipGetPathGradientFocusScales(brush: LPGPPATHGRADIENT | int, xScale: IPointer[REAL], yScale: IPointer[REAL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPPATHGRADIENT, REAL, REAL)
def GdipSetPathGradientFocusScales(brush: LPGPPATHGRADIENT | int, xScale: float, yScale: float) -> int: ...

# LinearGradientBrush

@gdiplus.foreign(GPSTATUS, PTR(PointF), PTR(PointF), ARGB, ARGB, WrapMode, PTR(LPGPLINEGRADIENT))
def GdipCreateLineBrush(point1: IPointer[PointF], point2: IPointer[PointF], color1: int, color2: int, wrapMode: int, lineGradient: IPointer[LPGPLINEGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(POINT), PTR(POINT), ARGB, ARGB, WrapMode, PTR(LPGPLINEGRADIENT))
def GdipCreateLineBrushI(point1: IPointer[POINT], point2: IPointer[POINT], color1: int, color2: int, wrapMode: int, lineGradient: IPointer[LPGPLINEGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(RectF), ARGB, ARGB, LinearGradientMode, WrapMode, PTR(LPGPLINEGRADIENT))
def GdipCreateLineBrushFromRect(rect: IPointer[RectF], color1: int, color2: int, mode: int, wrapMode: int, lineGradient: IPointer[LPGPLINEGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(RECT), ARGB, ARGB, LinearGradientMode, WrapMode, PTR(LPGPLINEGRADIENT))
def GdipCreateLineBrushFromRectI(rect: IPointer[RECT], color1: int, color2: int, mode: int, wrapMode: int, lineGradient: IPointer[LPGPLINEGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(RectF), ARGB, ARGB, REAL, BOOL, WrapMode, PTR(LPGPLINEGRADIENT))
def GdipCreateLineBrushFromRectWithAngle(rect: IPointer[RectF], color1: int, color2: int, angle: float, isAngleScalable: int, wrapMode: int, lineGradient: IPointer[LPGPLINEGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(RECT), ARGB, ARGB, REAL, BOOL, WrapMode, PTR(LPGPLINEGRADIENT))
def GdipCreateLineBrushFromRectWithAngleI(rect: IPointer[RECT], color1: int, color2: int, angle: float, isAngleScalable: int, wrapMode: int, lineGradient: IPointer[LPGPLINEGRADIENT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, ARGB, ARGB)
def GdipSetLineColors(brush: LPGPLINEGRADIENT | int, color1: int, color2: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(ARGB))
def GdipGetLineColors(brush: LPGPLINEGRADIENT | int, colors: IPointer[ARGB]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(RectF))
def GdipGetLineRect(brush: LPGPLINEGRADIENT | int, rect: IPointer[RectF]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(RECT))
def GdipGetLineRectI(brush: LPGPLINEGRADIENT | int, rect: IPointer[RECT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, BOOL)
def GdipSetLineGammaCorrection(brush: LPGPLINEGRADIENT | int, useGammaCorrection: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(BOOL))
def GdipGetLineGammaCorrection(brush: LPGPLINEGRADIENT | int, useGammaCorrection: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PINT)
def GdipGetLineBlendCount(brush: LPGPLINEGRADIENT | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(REAL), PTR(REAL), INT)
def GdipGetLineBlend(brush: LPGPLINEGRADIENT | int, blend: IPointer[REAL], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(REAL), PTR(REAL), INT)
def GdipSetLineBlend(brush: LPGPLINEGRADIENT | int, blend: IPointer[REAL], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PINT)
def GdipGetLinePresetBlendCount(brush: LPGPLINEGRADIENT | int, count: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(ARGB), PTR(REAL), INT)
def GdipGetLinePresetBlend(brush: LPGPLINEGRADIENT | int, blend: IPointer[ARGB], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(ARGB), PTR(REAL), INT)
def GdipSetLinePresetBlend(brush: LPGPLINEGRADIENT | int, blend: IPointer[ARGB], positions: IPointer[REAL], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, REAL, REAL)
def GdipSetLineSigmaBlend(brush: LPGPLINEGRADIENT | int, focus: float, scale: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, REAL, REAL)
def GdipSetLineLinearBlend(brush: LPGPLINEGRADIENT | int, focus: float, scale: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, WrapMode)
def GdipSetLineWrapMode(brush: LPGPLINEGRADIENT | int, wrapmode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, PTR(WrapMode))
def GdipGetLineWrapMode(brush: LPGPLINEGRADIENT | int, wrapmode: IPointer[WrapMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, LPGPMATRIX)
def GdipGetLineTransform(brush: LPGPLINEGRADIENT | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, LPGPMATRIX)
def GdipSetLineTransform(brush: LPGPLINEGRADIENT | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT)
def GdipResetLineTransform(brush: LPGPLINEGRADIENT | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, LPGPMATRIX, MatrixOrder)
def GdipMultiplyLineTransform(brush: LPGPLINEGRADIENT | int, matrix: LPGPMATRIX | int, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, REAL, REAL, MatrixOrder)
def GdipTranslateLineTransform(brush: LPGPLINEGRADIENT | int, dx: float, dy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, REAL, REAL, MatrixOrder)
def GdipScaleLineTransform(brush: LPGPLINEGRADIENT | int, sx: float, sy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPLINEGRADIENT, REAL, MatrixOrder)
def GdipRotateLineTransform(brush: LPGPLINEGRADIENT | int, angle: float, order: int) -> int: ...

# Texture

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, WrapMode, PTR(LPGPTEXTURE))
def GdipCreateTexture(image: LPGPIMAGE | int, wrapmode: int, texture: IPointer[LPGPTEXTURE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, WrapMode, REAL, REAL, REAL, REAL, PTR(LPGPTEXTURE))
def GdipCreateTexture2(image: LPGPIMAGE | int, wrapmode: int, x: float, y: float, width: float, height: float, texture: IPointer[LPGPTEXTURE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, LPGPIMAGEATTRIBUTES, REAL, REAL, REAL, REAL, PTR(LPGPTEXTURE))
def GdipCreateTextureIA(image: LPGPIMAGE | int, imageAttributes: LPGPIMAGEATTRIBUTES | int, x: float, y: float, width: float, height: float, texture: IPointer[LPGPTEXTURE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, WrapMode, INT, INT, INT, INT, PTR(LPGPTEXTURE))
def GdipCreateTexture2I(image: LPGPIMAGE | int, wrapmode: int, x: int, y: int, width: int, height: int, texture: IPointer[LPGPTEXTURE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPIMAGE, LPGPIMAGEATTRIBUTES, INT, INT, INT, INT, PTR(LPGPTEXTURE))
def GdipCreateTextureIAI(image: LPGPIMAGE | int, imageAttributes: LPGPIMAGEATTRIBUTES | int, x: int, y: int, width: int, height: int, texture: IPointer[LPGPTEXTURE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, LPGPMATRIX)
def GdipGetTextureTransform(brush: LPGPTEXTURE | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, LPGPMATRIX)
def GdipSetTextureTransform(brush: LPGPTEXTURE | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE)
def GdipResetTextureTransform(brush: LPGPTEXTURE | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, LPGPMATRIX, MatrixOrder)
def GdipMultiplyTextureTransform(brush: LPGPTEXTURE | int, matrix: LPGPMATRIX | int, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, REAL, REAL, MatrixOrder)
def GdipTranslateTextureTransform(brush: LPGPTEXTURE | int, dx: float, dy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, REAL, REAL, MatrixOrder)
def GdipScaleTextureTransform(brush: LPGPTEXTURE | int, sx: float, sy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, REAL, MatrixOrder)
def GdipRotateTextureTransform(brush: LPGPTEXTURE | int, angle: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, WrapMode)
def GdipSetTextureWrapMode(brush: LPGPTEXTURE | int, wrapmode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, PTR(WrapMode))
def GdipGetTextureWrapMode(brush: LPGPTEXTURE | int, wrapmode: IPointer[WrapMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPTEXTURE, PTR(LPGPIMAGE))
def GdipGetTextureImage(brush: LPGPTEXTURE | int, image: IPointer[LPGPIMAGE]) -> int: ...

# Graphics

@gdiplus.foreign(GPSTATUS, LPGPGFX, FlushIntention)
def GdipFlush(graphics: LPGPGFX | int, intention: int) -> int: ...

@gdiplus.foreign(GPSTATUS, HDC, PTR(LPGPGFX))
def GdipCreateFromHDC(hdc: int | HANDLE, graphics: IPointer[LPGPGFX]) -> int: ...

@gdiplus.foreign(GPSTATUS, HDC, HANDLE, PTR(LPGPGFX))
def GdipCreateFromHDC2(hdc: int | HANDLE, hDevice: int | HANDLE, graphics: IPointer[LPGPGFX]) -> int: ...

@gdiplus.foreign(GPSTATUS, HWND, PTR(LPGPGFX))
def GdipCreateFromHWND(hwnd: int | HWND, graphics: IPointer[LPGPGFX]) -> int: ...

@gdiplus.foreign(GPSTATUS, HWND, PTR(LPGPGFX))
def GdipCreateFromHWNDICM(hwnd: int | HWND, graphics: IPointer[LPGPGFX]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX)
def GdipDeleteGraphics(graphics: LPGPGFX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(HDC))
def GdipGetDC(graphics: LPGPGFX | int, hdc: IPointer[HDC]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, HDC)
def GdipReleaseDC(graphics: LPGPGFX | int, hdc: int | HANDLE) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, CompositingMode)
def GdipSetCompositingMode(graphics: LPGPGFX | int, compositingMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(CompositingMode))
def GdipGetCompositingMode(graphics: LPGPGFX | int, compositingMode: IPointer[CompositingMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, INT, INT)
def GdipSetRenderingOrigin(graphics: LPGPGFX | int, x: int, y: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PINT, PINT)
def GdipGetRenderingOrigin(graphics: LPGPGFX | int, x: IPointer[INT], y: IPointer[INT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, CompositingQuality)
def GdipSetCompositingQuality(graphics: LPGPGFX | int, compositingQuality: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(CompositingQuality))
def GdipGetCompositingQuality(graphics: LPGPGFX | int, compositingQuality: IPointer[CompositingQuality]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, SmoothingMode)
def GdipSetSmoothingMode(graphics: LPGPGFX | int, smoothingMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(SmoothingMode))
def GdipGetSmoothingMode(graphics: LPGPGFX | int, smoothingMode: IPointer[SmoothingMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PixelOffsetMode)
def GdipSetPixelOffsetMode(graphics: LPGPGFX | int, pixelOffsetMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(PixelOffsetMode))
def GdipGetPixelOffsetMode(graphics: LPGPGFX | int, pixelOffsetMode: IPointer[PixelOffsetMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, TextRenderingHint)
def GdipSetTextRenderingHint(graphics: LPGPGFX | int, mode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(TextRenderingHint))
def GdipGetTextRenderingHint(graphics: LPGPGFX | int, mode: IPointer[TextRenderingHint]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, UINT)
def GdipSetTextContrast(graphics: LPGPGFX | int, contrast: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(UINT))
def GdipGetTextContrast(graphics: LPGPGFX | int, contrast: IPointer[UINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, InterpolationMode)
def GdipSetInterpolationMode(graphics: LPGPGFX | int, interpolationMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(GdiplusAbort))
def GdipGraphicsSetAbort(graphics: LPGPGFX | int, pIAbort: IPointer[GdiplusAbort]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(InterpolationMode))
def GdipGetInterpolationMode(graphics: LPGPGFX | int, interpolationMode: IPointer[InterpolationMode]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMATRIX)
def GdipSetWorldTransform(graphics: LPGPGFX | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX)
def GdipResetWorldTransform(graphics: LPGPGFX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMATRIX, MatrixOrder)
def GdipMultiplyWorldTransform(graphics: LPGPGFX | int, matrix: LPGPMATRIX | int, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL, REAL, MatrixOrder)
def GdipTranslateWorldTransform(graphics: LPGPGFX | int, dx: float, dy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL, REAL, MatrixOrder)
def GdipScaleWorldTransform(graphics: LPGPGFX | int, sx: float, sy: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL, MatrixOrder)
def GdipRotateWorldTransform(graphics: LPGPGFX | int, angle: float, order: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMATRIX)
def GdipGetWorldTransform(graphics: LPGPGFX | int, matrix: LPGPMATRIX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX)
def GdipResetPageTransform(graphics: LPGPGFX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(Unit))
def GdipGetPageUnit(graphics: LPGPGFX | int, unit: IPointer[Unit]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PFLOAT)
def GdipGetPageScale(graphics: LPGPGFX | int, scale: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, Unit)
def GdipSetPageUnit(graphics: LPGPGFX | int, unit: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL)
def GdipSetPageScale(graphics: LPGPGFX | int, scale: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PFLOAT)
def GdipGetDpiX(graphics: LPGPGFX | int, dpi: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PFLOAT)
def GdipGetDpiY(graphics: LPGPGFX | int, dpi: IPointer[FLOAT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, CoordinateSpace, CoordinateSpace, PTR(PointF), INT)
def GdipTransformPoints(graphics: LPGPGFX | int, destSpace: int, srcSpace: int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, CoordinateSpace, CoordinateSpace, PTR(POINT), INT)
def GdipTransformPointsI(graphics: LPGPGFX | int, destSpace: int, srcSpace: int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(ARGB))
def GdipGetNearestColor(graphics: LPGPGFX | int, argb: IPointer[ARGB]) -> int: ...

@gdiplus.foreign(HPALETTE)
def GdipCreateHalftonePalette() -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, REAL, REAL, REAL, REAL)
def GdipDrawLine(graphics: LPGPGFX | int, pen: LPGPPEN | int, x1: float, y1: float, x2: float, y2: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, INT, INT, INT, INT)
def GdipDrawLineI(graphics: LPGPGFX | int, pen: LPGPPEN | int, x1: int, y1: int, x2: int, y2: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT)
def GdipDrawLines(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT)
def GdipDrawLinesI(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, REAL, REAL, REAL, REAL, REAL, REAL)
def GdipDrawArc(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: float, y: float, width: float, height: float, startAngle: float, sweepAngle: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, INT, INT, INT, INT, REAL, REAL)
def GdipDrawArcI(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: int, y: int, width: int, height: int, startAngle: float, sweepAngle: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, REAL, REAL, REAL, REAL, REAL, REAL, REAL, REAL)
def GdipDrawBezier(graphics: LPGPGFX | int, pen: LPGPPEN | int, x1: float, y1: float, x2: float, y2: float, x3: float, y3: float, x4: float, y4: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, INT, INT, INT, INT, INT, INT, INT, INT)
def GdipDrawBezierI(graphics: LPGPGFX | int, pen: LPGPPEN | int, x1: int, y1: int, x2: int, y2: int, x3: int, y3: int, x4: int, y4: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT)
def GdipDrawBeziers(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT)
def GdipDrawBeziersI(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, REAL, REAL, REAL, REAL)
def GdipDrawRectangle(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, INT, INT, INT, INT)
def GdipDrawRectangleI(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: int, y: int, width: int, height: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(RectF), INT)
def GdipDrawRectangles(graphics: LPGPGFX | int, pen: LPGPPEN | int, rects: IPointer[RectF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(RECT), INT)
def GdipDrawRectanglesI(graphics: LPGPGFX | int, pen: LPGPPEN | int, rects: IPointer[RECT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, REAL, REAL, REAL, REAL)
def GdipDrawEllipse(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, INT, INT, INT, INT)
def GdipDrawEllipseI(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: int, y: int, width: int, height: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, REAL, REAL, REAL, REAL, REAL, REAL)
def GdipDrawPie(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: float, y: float, width: float, height: float, startAngle: float, sweepAngle: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, INT, INT, INT, INT, REAL, REAL)
def GdipDrawPieI(graphics: LPGPGFX | int, pen: LPGPPEN | int, x: int, y: int, width: int, height: int, startAngle: float, sweepAngle: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT)
def GdipDrawPolygon(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT)
def GdipDrawPolygonI(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, LPGPPATH)
def GdipDrawPath(graphics: LPGPGFX | int, pen: LPGPPEN | int, path: LPGPPATH | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT)
def GdipDrawCurve(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT)
def GdipDrawCurveI(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT, REAL)
def GdipDrawCurve2(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int, tension: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT, REAL)
def GdipDrawCurve2I(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int, tension: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT, INT, INT, REAL)
def GdipDrawCurve3(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int, offset: int, numberOfSegments: int, tension: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT, INT, INT, REAL)
def GdipDrawCurve3I(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int, offset: int, numberOfSegments: int, tension: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT)
def GdipDrawClosedCurve(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT)
def GdipDrawClosedCurveI(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(PointF), INT, REAL)
def GdipDrawClosedCurve2(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[PointF], count: int, tension: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPEN, PTR(POINT), INT, REAL)
def GdipDrawClosedCurve2I(graphics: LPGPGFX | int, pen: LPGPPEN | int, points: IPointer[POINT], count: int, tension: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, ARGB)
def GdipGraphicsClear(graphics: LPGPGFX | int, color: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, REAL, REAL, REAL, REAL)
def GdipFillRectangle(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, INT, INT, INT, INT)
def GdipFillRectangleI(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: int, y: int, width: int, height: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(RectF), INT)
def GdipFillRectangles(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, rects: IPointer[RectF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(RECT), INT)
def GdipFillRectanglesI(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, rects: IPointer[RECT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(PointF), INT, FillMode)
def GdipFillPolygon(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[PointF], count: int, fillMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(POINT), INT, FillMode)
def GdipFillPolygonI(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[POINT], count: int, fillMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(PointF), INT)
def GdipFillPolygon2(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(POINT), INT)
def GdipFillPolygon2I(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, REAL, REAL, REAL, REAL)
def GdipFillEllipse(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, INT, INT, INT, INT)
def GdipFillEllipseI(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: int, y: int, width: int, height: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, REAL, REAL, REAL, REAL, REAL, REAL)
def GdipFillPie(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: float, y: float, width: float, height: float, startAngle: float, sweepAngle: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, INT, INT, INT, INT, REAL, REAL)
def GdipFillPieI(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, x: int, y: int, width: int, height: int, startAngle: float, sweepAngle: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, LPGPPATH)
def GdipFillPath(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, path: LPGPPATH | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(PointF), INT)
def GdipFillClosedCurve(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(POINT), INT)
def GdipFillClosedCurveI(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(PointF), INT, REAL, FillMode)
def GdipFillClosedCurve2(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[PointF], count: int, tension: float, fillMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, PTR(POINT), INT, REAL, FillMode)
def GdipFillClosedCurve2I(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, points: IPointer[POINT], count: int, tension: float, fillMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPBRUSH, LPGPREGION)
def GdipFillRegion(graphics: LPGPGFX | int, brush: LPGPBRUSH | int, region: LPGPREGION | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, REAL, REAL)
def GdipDrawImage(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: float, y: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, INT, INT)
def GdipDrawImageI(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: int, y: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, REAL, REAL, REAL, REAL)
def GdipDrawImageRect(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: float, y: float, width: float, height: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, INT, INT, INT, INT)
def GdipDrawImageRectI(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: int, y: int, width: int, height: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, PTR(PointF), INT)
def GdipDrawImagePoints(graphics: LPGPGFX | int, image: LPGPIMAGE | int, dstpoints: IPointer[PointF], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, PTR(POINT), INT)
def GdipDrawImagePointsI(graphics: LPGPGFX | int, image: LPGPIMAGE | int, dstpoints: IPointer[POINT], count: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, REAL, REAL, REAL, REAL, REAL, REAL, Unit)
def GdipDrawImagePointRect(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: float, y: float, srcx: float, srcy: float, srcwidth: float, srcheight: float, srcUnit: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, INT, INT, INT, INT, INT, INT, Unit)
def GdipDrawImagePointRectI(graphics: LPGPGFX | int, image: LPGPIMAGE | int, x: int, y: int, srcx: int, srcy: int, srcwidth: int, srcheight: int, srcUnit: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, REAL, REAL, REAL, REAL, REAL, REAL, REAL, REAL, Unit, LPGPIMAGEATTRIBUTES, DrawImageAbort, PVOID)
def GdipDrawImageRectRect(graphics: LPGPGFX | int, image: LPGPIMAGE | int, dstx: float, dsty: float, dstwidth: float, dstheight: float, srcx: float, srcy: float, srcwidth: float, srcheight: float, srcUnit: int, imageAttributes: LPGPIMAGEATTRIBUTES | int, callback: FARPROC, callbackData: WT_ADDRLIKE) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, INT, INT, INT, INT, INT, INT, INT, INT, Unit, LPGPIMAGEATTRIBUTES, DrawImageAbort, PVOID)
def GdipDrawImageRectRectI(graphics: LPGPGFX | int, image: LPGPIMAGE | int, dstx: int, dsty: int, dstwidth: int, dstheight: int, srcx: int, srcy: int, srcwidth: int, srcheight: int, srcUnit: int, imageAttributes: LPGPIMAGEATTRIBUTES | int, callback: FARPROC, callbackData: WT_ADDRLIKE) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, PTR(PointF), INT, REAL, REAL, REAL, REAL, Unit, LPGPIMAGEATTRIBUTES, DrawImageAbort, PVOID)
def GdipDrawImagePointsRect(graphics: LPGPGFX | int, image: LPGPIMAGE | int, points: IPointer[PointF], count: int, srcx: float, srcy: float, srcwidth: float, srcheight: float, srcUnit: int, imageAttributes: LPGPIMAGEATTRIBUTES | int, callback: FARPROC, callbackData: WT_ADDRLIKE) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, PTR(POINT), INT, INT, INT, INT, INT, Unit, LPGPIMAGEATTRIBUTES, DrawImageAbort, PVOID)
def GdipDrawImagePointsRectI(graphics: LPGPGFX | int, image: LPGPIMAGE | int, points: IPointer[POINT], count: int, srcx: int, srcy: int, srcwidth: int, srcheight: int, srcUnit: int, imageAttributes: LPGPIMAGEATTRIBUTES | int, callback: FARPROC, callbackData: WT_ADDRLIKE) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPIMAGE, PTR(RectF), LPGPMATRIX, LPGPEFFECT, LPGPIMAGEATTRIBUTES, Unit)
def GdipDrawImageFX(graphics: LPGPGFX | int, image: LPGPIMAGE | int, source: IPointer[RectF], xForm: LPGPMATRIX | int, effect: LPGPEFFECT | int, imageAttributes: LPGPIMAGEATTRIBUTES | int, srcUnit: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(PointF), EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileDestPoint(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoint: IPointer[PointF], callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(POINT), EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileDestPointI(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoint: IPointer[POINT], callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(RectF), EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileDestRect(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destRect: IPointer[RectF], callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(RECT), EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileDestRectI(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destRect: IPointer[RECT], callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(PointF), INT, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileDestPoints(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoints: IPointer[PointF], count: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(POINT), INT, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileDestPointsI(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoints: IPointer[POINT], count: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(PointF), PTR(RectF), Unit, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileSrcRectDestPoint(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoint: IPointer[PointF], srcRect: IPointer[RectF], srcUnit: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(POINT), PTR(RECT), Unit, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileSrcRectDestPointI(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoint: IPointer[POINT], srcRect: IPointer[RECT], srcUnit: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(RectF), PTR(RectF), Unit, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileSrcRectDestRect(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destRect: IPointer[RectF], srcRect: IPointer[RectF], srcUnit: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(RECT), PTR(RECT), Unit, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileSrcRectDestRectI(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destRect: IPointer[RECT], srcRect: IPointer[RECT], srcUnit: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(PointF), INT, PTR(RectF), Unit, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileSrcRectDestPoints(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoints: IPointer[PointF], count: int, srcRect: IPointer[RectF], srcUnit: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPMETAFILE, PTR(POINT), INT, PTR(RECT), Unit, EnumerateMetafileProc, PVOID, LPGPIMAGEATTRIBUTES)
def GdipEnumerateMetafileSrcRectDestPointsI(graphics: LPGPGFX | int, metafile: LPGPMETAFILE | int, destPoints: IPointer[POINT], count: int, srcRect: IPointer[RECT], srcUnit: int, callback: FARPROC, callbackData: WT_ADDRLIKE, imageAttributes: LPGPIMAGEATTRIBUTES | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPMETAFILE, EmfPlusRecordType, UINT, UINT, PTR(BYTE))
def GdipPlayMetafileRecord(metafile: LPGPMETAFILE | int, recordType: int, flags: int, dataSize: int, data: IPointer[BYTE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPGFX, CombineMode)
def GdipSetClipGraphics(graphics: LPGPGFX | int, srcgraphics: LPGPGFX | int, combineMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL, REAL, REAL, REAL, CombineMode)
def GdipSetClipRect(graphics: LPGPGFX | int, x: float, y: float, width: float, height: float, combineMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, INT, INT, INT, INT, CombineMode)
def GdipSetClipRectI(graphics: LPGPGFX | int, x: int, y: int, width: int, height: int, combineMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPPATH, CombineMode)
def GdipSetClipPath(graphics: LPGPGFX | int, path: LPGPPATH | int, combineMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPREGION, CombineMode)
def GdipSetClipRegion(graphics: LPGPGFX | int, region: LPGPREGION | int, combineMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, HRGN, CombineMode)
def GdipSetClipHrgn(graphics: LPGPGFX | int, hRgn: int | HANDLE, combineMode: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX)
def GdipResetClip(graphics: LPGPGFX | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL, REAL)
def GdipTranslateClip(graphics: LPGPGFX | int, dx: float, dy: float) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, INT, INT)
def GdipTranslateClipI(graphics: LPGPGFX | int, dx: int, dy: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, LPGPREGION)
def GdipGetClip(graphics: LPGPGFX | int, region: LPGPREGION | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(RectF))
def GdipGetClipBounds(graphics: LPGPGFX | int, rect: IPointer[RectF]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(RECT))
def GdipGetClipBoundsI(graphics: LPGPGFX | int, rect: IPointer[RECT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(BOOL))
def GdipIsClipEmpty(graphics: LPGPGFX | int, result: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(RectF))
def GdipGetVisibleClipBounds(graphics: LPGPGFX | int, rect: IPointer[RectF]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(RECT))
def GdipGetVisibleClipBoundsI(graphics: LPGPGFX | int, rect: IPointer[RECT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(BOOL))
def GdipIsVisibleClipEmpty(graphics: LPGPGFX | int, result: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL, REAL, PTR(BOOL))
def GdipIsVisiblePoint(graphics: LPGPGFX | int, x: float, y: float, result: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, INT, INT, PTR(BOOL))
def GdipIsVisiblePointI(graphics: LPGPGFX | int, x: int, y: int, result: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, REAL, REAL, REAL, REAL, PTR(BOOL))
def GdipIsVisibleRect(graphics: LPGPGFX | int, x: float, y: float, width: float, height: float, result: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, INT, INT, INT, INT, PTR(BOOL))
def GdipIsVisibleRectI(graphics: LPGPGFX | int, x: int, y: int, width: int, height: int, result: IPointer[BOOL]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(GraphicsState))
def GdipSaveGraphics(graphics: LPGPGFX | int, state: IPointer[GraphicsState]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, GraphicsState)
def GdipRestoreGraphics(graphics: LPGPGFX | int, state: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(RectF), PTR(RectF), Unit, PTR(GraphicsContainer))
def GdipBeginContainer(graphics: LPGPGFX | int, dstrect: IPointer[RectF], srcrect: IPointer[RectF], unit: int, state: IPointer[GraphicsContainer]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(RECT), PTR(RECT), Unit, PTR(GraphicsContainer))
def GdipBeginContainerI(graphics: LPGPGFX | int, dstrect: IPointer[RECT], srcrect: IPointer[RECT], unit: int, state: IPointer[GraphicsContainer]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, PTR(GraphicsContainer))
def GdipBeginContainer2(graphics: LPGPGFX | int, state: IPointer[GraphicsContainer]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, GraphicsContainer)
def GdipEndContainer(graphics: LPGPGFX | int, state: int) -> int: ...

@gdiplus.foreign(GPSTATUS, HMETAFILE, PTR(WmfPlaceableFileHeader), PTR(MetafileHeader))
def GdipGetMetafileHeaderFromWmf(hWmf: int | HANDLE, header: IPointer[WmfPlaceableFileHeader], metafileHeader: IPointer[MetafileHeader]) -> int: ...

@gdiplus.foreign(GPSTATUS, HENHMETAFILE, PTR(MetafileHeader))
def GdipGetMetafileHeaderFromEmf(hEmf: int | HANDLE, header: IPointer[MetafileHeader]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPWSTR, PTR(MetafileHeader))
def GdipGetMetafileHeaderFromFile(filename: WT_LPWSTR, header: IPointer[MetafileHeader]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPSTREAM, PTR(MetafileHeader))
def GdipGetMetafileHeaderFromStream(stream: IPointer[IStream], header: IPointer[MetafileHeader]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPMETAFILE, PTR(MetafileHeader))
def GdipGetMetafileHeaderFromMetafile(metafile: LPGPMETAFILE | int, header: IPointer[MetafileHeader]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPMETAFILE, PTR(HENHMETAFILE))
def GdipGetHemfFromMetafile(metafile: LPGPMETAFILE | int, hEmf: IPointer[HENHMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPWSTR, UINT, PTR(LPSTREAM))
def GdipCreateStreamOnFile(filename: WT_LPWSTR, access: int, stream: IPointer[LPSTREAM]) -> int: ...

@gdiplus.foreign(GPSTATUS, HMETAFILE, BOOL, PTR(WmfPlaceableFileHeader), PTR(LPGPMETAFILE))
def GdipCreateMetafileFromWmf(hWmf: int | HANDLE, deleteWmf: int, wmfPlaceableFileHeader: IPointer[WmfPlaceableFileHeader], metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, HENHMETAFILE, BOOL, PTR(LPGPMETAFILE))
def GdipCreateMetafileFromEmf(hEmf: int | HANDLE, deleteEmf: int, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPWSTR, PTR(LPGPMETAFILE))
def GdipCreateMetafileFromFile(file: WT_LPWSTR, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPWSTR, PTR(WmfPlaceableFileHeader), PTR(LPGPMETAFILE))
def GdipCreateMetafileFromWmfFile(file: WT_LPWSTR, wmfPlaceableFileHeader: IPointer[WmfPlaceableFileHeader], metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPSTREAM, PTR(LPGPMETAFILE))
def GdipCreateMetafileFromStream(stream: IPointer[IStream], metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, HDC, EmfType, PTR(RectF), MetafileFrameUnit, LPWSTR, PTR(LPGPMETAFILE))
def GdipRecordMetafile(referenceHdc: int | HANDLE, type: int, frameRect: IPointer[RectF], frameUnit: int, description: WT_LPWSTR, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, HDC, EmfType, PTR(RECT), MetafileFrameUnit, LPWSTR, PTR(LPGPMETAFILE))
def GdipRecordMetafileI(referenceHdc: int | HANDLE, type: int, frameRect: IPointer[RECT], frameUnit: int, description: WT_LPWSTR, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPWSTR, HDC, EmfType, PTR(RectF), MetafileFrameUnit, LPWSTR, PTR(LPGPMETAFILE))
def GdipRecordMetafileFileName(fileName: WT_LPWSTR, referenceHdc: int | HANDLE, type: int, frameRect: IPointer[RectF], frameUnit: int, description: WT_LPWSTR, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPWSTR, HDC, EmfType, PTR(RECT), MetafileFrameUnit, LPWSTR, PTR(LPGPMETAFILE))
def GdipRecordMetafileFileNameI(fileName: WT_LPWSTR, referenceHdc: int | HANDLE, type: int, frameRect: IPointer[RECT], frameUnit: int, description: WT_LPWSTR, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPSTREAM, HDC, EmfType, PTR(RectF), MetafileFrameUnit, LPWSTR, PTR(LPGPMETAFILE))
def GdipRecordMetafileStream(stream: IPointer[IStream], referenceHdc: int | HANDLE, type: int, frameRect: IPointer[RectF], frameUnit: int, description: WT_LPWSTR, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPSTREAM, HDC, EmfType, PTR(RECT), MetafileFrameUnit, LPWSTR, PTR(LPGPMETAFILE))
def GdipRecordMetafileStreamI(stream: IPointer[IStream], referenceHdc: int | HANDLE, type: int, frameRect: IPointer[RECT], frameUnit: int, description: WT_LPWSTR, metafile: IPointer[LPGPMETAFILE]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPMETAFILE, UINT)
def GdipSetMetafileDownLevelRasterizationLimit(metafile: LPGPMETAFILE | int, metafileRasterizationLimitDpi: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPMETAFILE, PTR(UINT))
def GdipGetMetafileDownLevelRasterizationLimit(metafile: LPGPMETAFILE | int, metafileRasterizationLimitDpi: IPointer[UINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(UINT), PTR(UINT))
def GdipGetImageDecodersSize(numDecoders: IPointer[UINT], size: IPointer[UINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, UINT, UINT, PTR(ImageCodecInfo))
def GdipGetImageDecoders(numDecoders: int, size: int, decoders: IPointer[ImageCodecInfo]) -> int: ...

@gdiplus.foreign(GPSTATUS, PTR(UINT), PTR(UINT))
def GdipGetImageEncodersSize(numEncoders: IPointer[UINT], size: IPointer[UINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, UINT, UINT, PTR(ImageCodecInfo))
def GdipGetImageEncoders(numEncoders: int, size: int, encoders: IPointer[ImageCodecInfo]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPGFX, UINT, PTR(BYTE))
def GdipComment(graphics: LPGPGFX | int, sizeData: int, data: IPointer[BYTE]) -> int: ...

# Effect

# ============================================================================
# Effect GUIDs
# ============================================================================

BlurEffectGuid = GUID.string('{633C80A4-1843-482b-9EF2-BE2834C5FDD4}')
SharpenEffectGuid = GUID.string('{63CBF3EE-C526-402c-8F71-62C540BF5142}')
ColorMatrixEffectGuid = GUID.string('{718F2615-7933-40e3-A511-5F68FE14DD74}')
ColorLUTEffectGuid = GUID.string('{A7CE72A9-0F7F-40d7-B3CC-D0C02D5C3212}')
BrightnessContrastEffectGuid = GUID.string('{D3A1DBE1-8EC4-4c17-9F4C-EA97AD1C343D}')
HueSaturationLightnessEffectGuid = GUID.string('{8B2DD6C3-EB07-4d87-A5F0-7108E26A9C5F}')
LevelsEffectGuid = GUID.string('{99C354EC-2A31-4f3a-8C34-17A803B33A25}')
TintEffectGuid = GUID.string('{1077AF00-2848-4441-9489-44AD4C2D7A2C}')
ColorBalanceEffectGuid = GUID.string('{537E597D-251E-48da-9664-29CA496B70F8}')
RedEyeCorrectionEffectGuid = GUID.string('{74D29D05-69A4-4266-9549-3CC52836B632}')
ColorCurveEffectGuid = GUID.string('{DD6A0022-58E4-4a67-9D9B-D48EB881A53D}')

# ============================================================================
# Effect parameter structures
# ============================================================================

class SharpenParams(CStructure):
    _fields_ = [
        ("radius", FLOAT),
        ("amount", FLOAT)
    ]
    radius: float
    amount: float
LPSHARPENPARAMS = POINTER(SharpenParams)

class BlurParams(CStructure):
    _fields_ = [
        ("radius", FLOAT),
        ("expandEdge", BOOL)
    ]
    radius: float
    expandEdge: int
LPBLURPARAMS = POINTER(BlurParams)

class BrightnessContrastParams(CStructure):
    _fields_ = [
        ("brightnessLevel", INT),
        ("contrastLevel", INT)
    ]
    brightnessLevel: int
    contrastLevel: int
LPBRIGHTNESSCONTRASTPARAMS = POINTER(BrightnessContrastParams)

class RedEyeCorrectionParams(CStructure):
    _fields_ = [
        ("numberOfAreas", UINT),
        ("areas", LPRECT)
    ]
    numberOfAreas: int
    areas: IPointer[RECT]
LPREDEYECORRECTIONPARAMS = POINTER(RedEyeCorrectionParams)

class HueSaturationLightnessParams(CStructure):
    _fields_ = [
        ("hueLevel", INT),
        ("saturationLevel", INT),
        ("lightnessLevel", INT)
    ]
    hueLevel: int
    saturationLevel: int
    lightnessLevel: int
LPHUESATURATIONLIGHTNESSPARAMS = POINTER(HueSaturationLightnessParams)

class TintParams(CStructure):
    _fields_ = [
        ("hue", INT),
        ("amount", INT)
    ]
    hue: int
    amount: int
LPTINTPARAMS = POINTER(TintParams)

class LevelsParams(CStructure):
    _fields_ = [
        ("highlight", INT),
        ("midtone", INT),
        ("shadow", INT)
    ]
    highlight: int
    midtone: int
    shadow: int
LPLEVELSPARAMS = POINTER(LevelsParams)

class ColorBalanceParams(CStructure):
    _fields_ = [
        ("cyanRed", INT),
        ("magentaGreen", INT),
        ("yellowBlue", INT)
    ]
    cyanRed: int
    magentaGreen: int
    yellowBlue: int
LPCOLORBALANCEPARAMS = POINTER(ColorBalanceParams)

class ColorChannelLUT(CStructure):
    _fields_ = [
        ("lut", BYTE * 256)
    ]
    lut: IArray[int]
LPCOLORCHANNELLUT = POINTER(ColorChannelLUT)

class ColorLUTParams(CStructure):
    _fields_ = [
        ("lutB", ColorChannelLUT),
        ("lutG", ColorChannelLUT),
        ("lutR", ColorChannelLUT),
        ("lutA", ColorChannelLUT)
    ]
    lutB: ColorChannelLUT
    lutG: ColorChannelLUT
    lutR: ColorChannelLUT
    lutA: ColorChannelLUT
LPCOLORLUTPARAMS = POINTER(ColorLUTParams)

# CurveAdjustments
AdjustExposure = 0
AdjustDensity = 1
AdjustContrast = 2
AdjustHighlight = 3
AdjustShadow = 4
AdjustMidtone = 5
AdjustWhiteSaturation = 6
AdjustBlackSaturation = 7
CurveAdjustments = INT

# CurveChannel
CurveChannelAll = 0
CurveChannelRed = 1
CurveChannelGreen = 2
CurveChannelBlue = 3
CurveChannel = INT

class ColorCurveParams(CStructure):
    _fields_ = [
        ("adjustment", CurveAdjustments),
        ("channel", CurveChannel),
        ("adjustValue", INT)
    ]
    adjustment: int
    channel: int
    adjustValue: int
LPCOLORCURVEPARAMS = POINTER(ColorCurveParams)

# ============================================================================
# Effect signatures
# ============================================================================

LPGPEFFECT = PVOID

@gdiplus.foreign(GPSTATUS, GUID, PTR(LPGPEFFECT))
def GdipCreateEffect(guid: GUID, effect: IPointer[LPGPEFFECT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPEFFECT)
def GdipDeleteEffect(effect: LPGPEFFECT | int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPEFFECT, PTR(UINT))
def GdipGetEffectParameterSize(effect: LPGPEFFECT | int, size: IPointer[UINT]) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPEFFECT, PVOID, UINT)
def GdipSetEffectParameters(effect: LPGPEFFECT | int, params: WT_ADDRLIKE, size: int) -> int: ...

@gdiplus.foreign(GPSTATUS, LPGPEFFECT, PTR(UINT), PVOID)
def GdipGetEffectParameters(effect: LPGPEFFECT | int, size: IPointer[UINT], params: WT_ADDRLIKE) -> int: ...

# *****


class GdipError(RuntimeError):
    GDIP_ERROR_MAP: dict[int, int] = {
        Ok: S_OK,
        GenericError: E_FAIL,
        InvalidParameter: E_INVALIDARG,
        OutOfMemory: E_OUTOFMEMORY,
        ObjectBusy: MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_BUSY),
        InsufficientBuffer: MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_INSUFFICIENT_BUFFER),
        NotImplemented: E_NOTIMPL,
        Aborted: E_ABORT,
        FileNotFound: MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_FILE_NOT_FOUND),
        ValueOverflow: MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_ARITHMETIC_OVERFLOW),
        AccessDenied: E_ACCESSDENIED,
        UnknownImageFormat: HRESULT(0x88982F07).value, # WINCODEC_ERR_UNKNOWNIMAGEFORMAT
        FontFamilyNotFound: HRESULT(0x88985002).value, # DWRITE_E_NOFONT
        FontStyleNotFound: HRESULT(0x88985009).value, # DWRITE_E_UNSUPPORTEDOPERATION
        NotTrueTypeFont: HRESULT(0x88985000).value, # DWRITE_E_FILEFORMAT
        UnsupportedGdiplusVersion: HRESULT(0x88982F0B).value, # WINCODEC_ERR_UNSUPPORTEDVERSION
        PropertyNotFound: E_INVALIDARG,
        PropertyNotSupported: E_INVALIDARG,
        ProfileNotFound: MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, ERROR_PROFILE_NOT_FOUND),
        GdiplusNotInitialized: HRESULT(0x88982F0C).value # WINCODEC_ERR_NOTINITIALIZED
    }
    
    def __init__(self, code: int):
        if code == Win32Error:
            code = MAKE_HRESULT(SEVERITY_ERROR, FACILITY_WIN32, GetLastError())
        else:
            code = self.GDIP_ERROR_MAP.get(code, E_UNEXPECTED)
        super().__init__(f'{win_errors[code]}')

class Gdiplus:
    def RectF_to_Rect(rect: RectF) -> Rect:
        return Rect.create(rect.X, rect.Y, rect.Width, rect.Height)
    
    def Rect_to_RectF(rect: RECT) -> RectF:
        return RectF(rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
    
    TOKEN = ULONG_PTR()
    
    @classmethod
    def startup(cls):
        """
        Initialize the GDI+.
        """
        input = GdiplusStartupInput()
        status = GdiplusStartup(byref(cls.TOKEN), input.ref(), NULL)
        if status != Ok:
            raise GdipError(status)
        
    @classmethod
    def shutdown(cls):
        """
        Uninitialize the GDI+.
        """
        GdiplusShutdown(cls.TOKEN.value)
    
    class Graphics(Handle):
        """
        The GDI+ graphics class.
        """

        @classmethod
        def create(cls, dc: int | HANDLE) -> 'Gdiplus.Graphics':
            """
            Create the GDI+ Graphics from `win.abs.core.handle.DC` or `HDC`.
            """
            gfx = LPGPGFX()
            status = GdipCreateFromHDC(dc, byref(gfx))
            if status != Ok:
                raise GdipError(status)
            return cls(gfx.value)

        @classmethod
        def create_from_hdc2(cls, dc: int | HANDLE, device: int | HANDLE) -> 'Gdiplus.Graphics':
            """
            Create the GDI+ Graphics from a device context and a device handle.
            """
            gfx = LPGPGFX()
            status = GdipCreateFromHDC2(dc, device, byref(gfx))
            if status != Ok:
                raise GdipError(status)
            return cls(gfx.value)

        @classmethod
        def create_from_hwnd(cls, hwnd: int | HWND, icm: bool = False) -> 'Gdiplus.Graphics':
            """
            Create the GDI+ Graphics from a window handle.
            """
            gfx = LPGPGFX()
            status = GdipCreateFromHWND(hwnd, byref(gfx))
            if status != Ok:
                raise GdipError(status)
            return cls(gfx.value)

        @classmethod
        def create_from_hwnd_icm(cls, hwnd: int | HWND) -> 'Gdiplus.Graphics':
            """
            Create the GDI+ Graphics from a window handle using Image Color Management (ICM).
            """
            gfx = LPGPGFX()
            status = GdipCreateFromHWNDICM(hwnd, byref(gfx))
            if status != Ok:
                raise GdipError(status)
            return cls(gfx.value)

        def close(self):
            status = GdipDeleteGraphics(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True

        def flush(self, intention: int = FlushIntentionFlush):
            """
            Flush all pending graphics operations.
            """
            status = GdipFlush(self, intention)
            if status != Ok:
                raise GdipError(status)

        def get_hdc(self) -> HDC:
            """
            Get a handle to the device context associated with this Graphics object.
            """
            hdc = HDC()
            status = GdipGetDC(self, byref(hdc))
            if status != Ok:
                raise GdipError(status)
            return hdc

        def release_hdc(self, hdc: int | HANDLE):
            """
            Release a device context handle obtained by a previous call to `get_hdc`.
            """
            status = GdipReleaseDC(self, hdc)
            if status != Ok:
                raise GdipError(status)

        def draw_string(self, text: str, font: 'Gdiplus.Font', rect: RECT | RectF, brush: 'Gdiplus.Brush', format: TUnion['Gdiplus.StringFormat', None] = None):
            """
            Draw the string.
            """
            if isinstance(rect, RECT):
                rect = RectF(rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            status = GdipDrawString(self, text, len(text), font, rect.ref(), format, brush)
            if status != Ok:
                raise GdipError(status)

        @property
        def smoothing_mode(self) -> int:
            smoothing_mode = SmoothingMode()
            status = GdipGetSmoothingMode(self, byref(smoothing_mode))
            if status != Ok:
                raise GdipError(status)
            return smoothing_mode.value

        @smoothing_mode.setter
        def smoothing_mode(self, smoothing_mode: int):
            status = GdipSetSmoothingMode(self, smoothing_mode)
            if status != Ok:
                raise GdipError(status)

        def fill(self, rect: RECT | RectF, brush: 'Gdiplus.Brush'):
            if isinstance(rect, RECT):
                rect = RectF(rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            status = GdipFillRectangle(self, brush, rect.X, rect.Y, rect.Width, rect.Height)
            if status != Ok:
                raise GdipError(status)

        def fill_rectangles(self, rects: Sequence[RECT | RectF], brush: 'Gdiplus.Brush'):
            """
            Fill the interiors of a sequence of rectangles.
            """
            if not rects:
                return
            if isinstance(rects[0], RECT):
                array = (RECT * len(rects))()
                for i, rect in enumerate(rects):
                    array[i] = rect
                status = GdipFillRectanglesI(self, brush, array, len(rects))
            else:
                array = (RectF * len(rects))()
                for i, rect in enumerate(rects):
                    array[i] = rect
                status = GdipFillRectangles(self, brush, array, len(rects))
            if status != Ok:
                raise GdipError(status)

        @property
        def compositing_mode(self) -> int:
            compositing_mode = CompositingMode()
            status = GdipGetCompositingMode(self, byref(compositing_mode))
            if status != Ok:
                raise GdipError(status)
            return compositing_mode.value

        @compositing_mode.setter
        def compositing_mode(self, compositing_mode: int):
            status = GdipSetCompositingMode(self, compositing_mode)
            if status != Ok:
                raise GdipError(status)

        @property
        def rendering_origin(self) -> tuple[int, int]:
            x = INT()
            y = INT()
            status = GdipGetRenderingOrigin(self, byref(x), byref(y))
            if status != Ok:
                raise GdipError(status)
            return x.value, y.value

        @rendering_origin.setter
        def rendering_origin(self, origin: tuple[int, int]):
            x, y = origin
            status = GdipSetRenderingOrigin(self, x, y)
            if status != Ok:
                raise GdipError(status)

        @property
        def compositing_quality(self) -> int:
            compositing_quality = CompositingQuality()
            status = GdipGetCompositingQuality(self, byref(compositing_quality))
            if status != Ok:
                raise GdipError(status)
            return compositing_quality.value

        @compositing_quality.setter
        def compositing_quality(self, compositing_quality: int):
            status = GdipSetCompositingQuality(self, compositing_quality)
            if status != Ok:
                raise GdipError(status)

        @property
        def text_rendering_hint(self) -> int:
            mode = TextRenderingHint()
            status = GdipGetTextRenderingHint(self, byref(mode))
            if status != Ok:
                raise GdipError(status)
            return mode.value

        @text_rendering_hint.setter
        def text_rendering_hint(self, mode: int):
            status = GdipSetTextRenderingHint(self, mode)
            if status != Ok:
                raise GdipError(status)

        @property
        def text_contrast(self) -> int:
            contrast = UINT()
            status = GdipGetTextContrast(self, byref(contrast))
            if status != Ok:
                raise GdipError(status)
            return contrast.value

        @text_contrast.setter
        def text_contrast(self, contrast: int):
            status = GdipSetTextContrast(self, contrast)
            if status != Ok:
                raise GdipError(status)

        @property
        def interpolation_mode(self) -> int:
            interpolation_mode = InterpolationMode()
            status = GdipGetInterpolationMode(self, byref(interpolation_mode))
            if status != Ok:
                raise GdipError(status)
            return interpolation_mode.value

        @interpolation_mode.setter
        def interpolation_mode(self, interpolation_mode: int):
            status = GdipSetInterpolationMode(self, interpolation_mode)
            if status != Ok:
                raise GdipError(status)

        def set_abort(self, abort: GdiplusAbort):
            """
            Set the abort object for this Graphics object.
            """
            status = GdipGraphicsSetAbort(self, byref(abort))
            if status != Ok:
                raise GdipError(status)

        @property
        def transform(self) -> tuple[float, float, float, float, float, float]:
            """
            Get the world transformation matrix of this Graphics object.
            """
            transform = (FLOAT*6)()
            status = GdipGetWorldTransform(self, transform)
            if status != Ok:
                raise GdipError(status)
            return tuple(transform)

        @transform.setter
        def transform(self, transform: XFORM | Iterable[float] | Iterable[Iterable[float]]):
            """
            Set the world transformation of this Graphics object.
            """
            if not isinstance(transform, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(transform)
                if len(l) != 6:
                    raise ValueError('Invalid transform matrix')
                transform_mem = (FLOAT*6)(*l)
                transform = i_cast(transform_mem, PTR(XFORM)).contents
            else:
                transform = byref(transform)
            status = GdipSetWorldTransform(self, transform)
            if status != Ok:
                raise GdipError(status)

        def reset_transform(self):
            """
            Set the world transformation matrix of this Graphics object to the identity matrix.
            """
            status = GdipResetWorldTransform(self)
            if status != Ok:
                raise GdipError(status)

        def multiply_transform(self, matrix: ColorMatrix | Iterable[float] | Iterable[Iterable[float]], order: int = MatrixOrderPrepend):
            """
            Update this Graphics object's world transformation matrix with the product of itself and another matrix.
            """
            if not isinstance(matrix, ColorMatrix):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(matrix)
                if len(l) != 5*5:
                    raise ValueError('Invalid matrix')
                matrix_mem = (FLOAT*(5*5))(*l)
                matrix = i_cast(matrix_mem, PTR(ColorMatrix)).contents
            status = GdipMultiplyWorldTransform(self, matrix, order)
            if status != Ok:
                raise GdipError(status)

        def translate_transform(self, dx: float, dy: float, order: int = MatrixOrderPrepend):
            """
            Update this Graphics object's world transformation matrix with the product of itself and a translation matrix.
            """
            status = GdipTranslateWorldTransform(self, dx, dy, order)
            if status != Ok:
                raise GdipError(status)

        def scale_transform(self, sx: float, sy: float, order: int = MatrixOrderPrepend):
            """
            Update this Graphics object's world transformation matrix with the product of itself and a scaling matrix.
            """
            status = GdipScaleWorldTransform(self, sx, sy, order)
            if status != Ok:
                raise GdipError(status)

        def rotate_transform(self, angle: float, order: int = MatrixOrderPrepend):
            """
            Update the world transformation matrix of this Graphics object with the product of itself and a rotation matrix.
            """
            status = GdipRotateWorldTransform(self, angle, order)
            if status != Ok:
                raise GdipError(status)

        def reset_page_transform(self):
            """
            Reset the page transform matrix to identity.
            """
            status = GdipResetPageTransform(self)
            if status != Ok:
                raise GdipError(status)

        @property
        def page_unit(self) -> int:
            unit = Unit()
            status = GdipGetPageUnit(self, byref(unit))
            if status != Ok:
                raise GdipError(status)
            return unit.value

        @page_unit.setter
        def page_unit(self, unit: int):
            status = GdipSetPageUnit(self, unit)
            if status != Ok:
                raise GdipError(status)

        @property
        def page_scale(self) -> float:
            scale = FLOAT()
            status = GdipGetPageScale(self, byref(scale))
            if status != Ok:
                raise GdipError(status)
            return scale.value

        @page_scale.setter
        def page_scale(self, scale: float):
            status = GdipSetPageScale(self, scale)
            if status != Ok:
                raise GdipError(status)

        @property
        def dpi_x(self) -> float:
            dpi = FLOAT()
            status = GdipGetDpiX(self, byref(dpi))
            if status != Ok:
                raise GdipError(status)
            return dpi.value

        @property
        def dpi_y(self) -> float:
            dpi = FLOAT()
            status = GdipGetDpiY(self, byref(dpi))
            if status != Ok:
                raise GdipError(status)
            return dpi.value

        def transform_points(self, dest_space: int, src_space: int, points: Sequence[PointF | tuple[float, float]]):
            """
            Convert an array of points from one coordinate space to another.
            The conversion is based on the current world and page transformations of this Graphics object.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipTransformPoints(self, dest_space, src_space, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def transform_points_i(self, dest_space: int, src_space: int, points: Sequence[POINT | tuple[int, int]]):
            """
            Convert an array of integer points from one coordinate space to another.
            The conversion is based on the current world and page transformations of this Graphics object.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipTransformPointsI(self, dest_space, src_space, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def get_nearest_color(self, color: Color.IConvertibleColor) -> Color.ARGB:
            """
            Get the nearest color to the color that is passed in.
            This method works on 8-bits per pixel or lower display devices for which there is an 8-bit color palette.
            """
            argb = DWORD(int(color.argb()))
            status = GdipGetNearestColor(self, byref(argb))
            if status != Ok:
                raise GdipError(status)
            return Color.ARGB(argb.value)

        @classmethod
        def get_halftone_palette(cls) -> Palette:
            """
            Get a Windows halftone palette.
            """
            return Palette(GdipCreateHalftonePalette())

        def draw_line(self, pen: 'Gdiplus.Pen', x1: float, y1: float, x2: float, y2: float):
            """
            Draw a line that connects two points.
            """
            status = GdipDrawLine(self, pen, x1, y1, x2, y2)
            if status != Ok:
                raise GdipError(status)

        def draw_line_i(self, pen: 'Gdiplus.Pen', x1: int, y1: int, x2: int, y2: int):
            """
            Draw a line that connects two points using integer coordinates.
            """
            status = GdipDrawLineI(self, pen, x1, y1, x2, y2)
            if status != Ok:
                raise GdipError(status)

        def draw_lines(self, pen: 'Gdiplus.Pen', points: Sequence[PointF | tuple[float, float]]):
            """
            Draw a sequence of connected lines.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipDrawLines(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_lines_i(self, pen: 'Gdiplus.Pen', points: Sequence[POINT | tuple[int, int]]):
            """
            Draw a sequence of connected lines using integer points.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipDrawLinesI(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_arc(self, pen: 'Gdiplus.Pen', x: float, y: float, width: float, height: float,
                    start_angle: float, sweep_angle: float):
            """
            Draw an arc. The arc is part of an ellipse.
            """
            status = GdipDrawArc(self, pen, x, y, width, height, start_angle, sweep_angle)
            if status != Ok:
                raise GdipError(status)

        def draw_arc_i(self, pen: 'Gdiplus.Pen', x: int, y: int, width: int, height: int,
                    start_angle: float, sweep_angle: float):
            """
            Draw an arc using integer coordinates. The arc is part of an ellipse.
            """
            status = GdipDrawArcI(self, pen, x, y, width, height, start_angle, sweep_angle)
            if status != Ok:
                raise GdipError(status)

        def draw_bezier(self, pen: 'Gdiplus.Pen', x1: float, y1: float, x2: float, y2: float,
                        x3: float, y3: float, x4: float, y4: float):
            """
            Draw a Bezier spline.
            """
            status = GdipDrawBezier(self, pen, x1, y1, x2, y2, x3, y3, x4, y4)
            if status != Ok:
                raise GdipError(status)

        def draw_bezier_i(self, pen: 'Gdiplus.Pen', x1: int, y1: int, x2: int, y2: int,
                        x3: int, y3: int, x4: int, y4: int):
            """
            Draw a Bezier spline using integer coordinates.
            """
            status = GdipDrawBezierI(self, pen, x1, y1, x2, y2, x3, y3, x4, y4)
            if status != Ok:
                raise GdipError(status)

        def draw_beziers(self, pen: 'Gdiplus.Pen', points: Sequence[PointF | tuple[float, float]]):
            """
            Draw a sequence of connected Bezier splines.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipDrawBeziers(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_beziers_i(self, pen: 'Gdiplus.Pen', points: Sequence[POINT | tuple[int, int]]):
            """
            Draw a sequence of connected Bezier splines using integer points.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipDrawBeziersI(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_rectangle(self, rect: RECT | RectF, pen: 'Gdiplus.Pen'):
            if isinstance(rect, RECT):
                rect = RectF(rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            status = GdipDrawRectangle(self, pen, rect.X, rect.Y, rect.Width, rect.Height)
            if status != Ok:
                raise GdipError(status)

        def draw_rectangle_i(self, rect: RECT, pen: 'Gdiplus.Pen'):
            """
            Draw a rectangle using integer coordinates.
            """
            status = GdipDrawRectangleI(self, pen, rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            if status != Ok:
                raise GdipError(status)

        def draw_rectangles(self, rects: Sequence[RECT | RectF], pen: 'Gdiplus.Pen'):
            """
            Draw a sequence of rectangles.
            """
            if not rects:
                return
            if isinstance(rects[0], RECT):
                array = (RECT * len(rects))()
                for i, rect in enumerate(rects):
                    array[i] = rect
                status = GdipDrawRectanglesI(self, pen, array, len(rects))
            else:
                array = (RectF * len(rects))()
                for i, rect in enumerate(rects):
                    array[i] = rect
                status = GdipDrawRectangles(self, pen, array, len(rects))
            if status != Ok:
                raise GdipError(status)

        def draw_pie(self, pen: 'Gdiplus.Pen', x: float, y: float, width: float, height: float,
                    start_angle: float, sweep_angle: float):
            """
            Draw a pie.
            """
            status = GdipDrawPie(self, pen, x, y, width, height, start_angle, sweep_angle)
            if status != Ok:
                raise GdipError(status)

        def draw_pie_i(self, pen: 'Gdiplus.Pen', x: int, y: int, width: int, height: int,
                    start_angle: float, sweep_angle: float):
            """
            Draw a pie using integer coordinates.
            """
            status = GdipDrawPieI(self, pen, x, y, width, height, start_angle, sweep_angle)
            if status != Ok:
                raise GdipError(status)

        def draw_polygon(self, pen: 'Gdiplus.Pen', points: Sequence[PointF | tuple[float, float]]):
            """
            Draw a polygon.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipDrawPolygon(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_polygon_i(self, pen: 'Gdiplus.Pen', points: Sequence[POINT | tuple[int, int]]):
            """
            Draw a polygon using integer points.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipDrawPolygonI(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_path(self, pen: 'Gdiplus.Pen', path: 'Gdiplus.GraphicsPath'):
            """
            Draw a sequence of lines and curves defined by a GraphicsPath object.
            """
            status = GdipDrawPath(self, pen, path)
            if status != Ok:
                raise GdipError(status)

        def draw_curve(self, pen: 'Gdiplus.Pen', points: Sequence[PointF | tuple[float, float]],
                    tension: float = 0.5, offset: int = 0, number_of_segments: int = 0):
            """
            Draw a cardinal spline.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            if offset != 0 or number_of_segments != 0:
                status = GdipDrawCurve3(self, pen, array, len(points), offset, number_of_segments, tension)
            elif tension != 0.5:
                status = GdipDrawCurve2(self, pen, array, len(points), tension)
            else:
                status = GdipDrawCurve(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_curve_i(self, pen: 'Gdiplus.Pen', points: Sequence[POINT | tuple[int, int]],
                        tension: float = 0.5, offset: int = 0, number_of_segments: int = 0):
            """
            Draw a cardinal spline using integer points.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            if offset != 0 or number_of_segments != 0:
                status = GdipDrawCurve3I(self, pen, array, len(points), offset, number_of_segments, tension)
            elif tension != 0.5:
                status = GdipDrawCurve2I(self, pen, array, len(points), tension)
            else:
                status = GdipDrawCurveI(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_closed_curve(self, pen: 'Gdiplus.Pen', points: Sequence[PointF | tuple[float, float]],
                            tension: float = 0.5):
            """
            Draw a closed cardinal spline.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            if tension != 0.5:
                status = GdipDrawClosedCurve2(self, pen, array, len(points), tension)
            else:
                status = GdipDrawClosedCurve(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def draw_closed_curve_i(self, pen: 'Gdiplus.Pen', points: Sequence[POINT | tuple[int, int]],
                                tension: float = 0.5):
            """
            Draw a closed cardinal spline using integer points.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            if tension != 0.5:
                status = GdipDrawClosedCurve2I(self, pen, array, len(points), tension)
            else:
                status = GdipDrawClosedCurveI(self, pen, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def clear(self, color: Color.IConvertibleColor):
            status = GdipGraphicsClear(self, int(color.argb()))
            if status != Ok:
                raise GdipError(status)

        def fill_rectangle(self, rect: RECT | RectF, brush: 'Gdiplus.Brush'):
            """
            Use a brush to fill the interior of a rectangle.
            """
            if isinstance(rect, RECT):
                rect = Gdiplus.Rect_to_RectF(rect)
            status = GdipFillRectangle(self, brush, rect.X, rect.Y, rect.Width, rect.Height)
            if status != Ok:
                raise GdipError(status)

        def fill_rectangle_i(self, rect: RECT, brush: 'Gdiplus.Brush'):
            """
            Use a brush to fill the interior of a rectangle using integer coordinates.
            """
            status = GdipFillRectangleI(self, brush, rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            if status != Ok:
                raise GdipError(status)

        def fill_polygon(self, brush: 'Gdiplus.Brush', points: Sequence[PointF | tuple[float, float]],
                        fill_mode: int = FillModeAlternate):
            """
            Use a brush to fill the interior of a polygon.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipFillPolygon(self, brush, array, len(points), fill_mode)
            if status != Ok:
                raise GdipError(status)

        def fill_polygon_i(self, brush: 'Gdiplus.Brush', points: Sequence[POINT | tuple[int, int]],
                        fill_mode: int = FillModeAlternate):
            """
            Use a brush to fill the interior of a polygon using integer points.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipFillPolygonI(self, brush, array, len(points), fill_mode)
            if status != Ok:
                raise GdipError(status)

        def fill_polygon_2(self, brush: 'Gdiplus.Brush', points: Sequence[PointF | tuple[float, float]]):
            """
            Fill a polygon with a brush using FillModeAlternate.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipFillPolygon2(self, brush, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def fill_polygon_2_i(self, brush: 'Gdiplus.Brush', points: Sequence[POINT | tuple[int, int]]):
            """
            Fill a polygon with a brush using FillModeAlternate and integer points.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipFillPolygon2I(self, brush, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def fill_ellipse(self, brush: 'Gdiplus.Brush', rect: RECT | RectF):
            if isinstance(rect, RECT):
                rect = Gdiplus.Rect_to_RectF(rect)
            status = GdipFillEllipse(self, brush, rect.X, rect.Y, rect.Width, rect.Height)
            if status != Ok:
                raise GdipError(status)

        def fill_ellipse_i(self, brush: 'Gdiplus.Brush', rect: RECT):
            """
            Use a brush to fill the interior of an ellipse using integer coordinates.
            """
            status = GdipFillEllipseI(self, brush, rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            if status != Ok:
                raise GdipError(status)

        def fill_pie(self, brush: 'Gdiplus.Brush', x: float, y: float, width: float, height: float,
                    start_angle: float, sweep_angle: float):
            """
            Use a brush to fill the interior of a pie.
            """
            status = GdipFillPie(self, brush, x, y, width, height, start_angle, sweep_angle)
            if status != Ok:
                raise GdipError(status)

        def fill_pie_i(self, brush: 'Gdiplus.Brush', x: int, y: int, width: int, height: int,
                    start_angle: float, sweep_angle: float):
            """
            Use a brush to fill the interior of a pie using integer coordinates.
            """
            status = GdipFillPieI(self, brush, x, y, width, height, start_angle, sweep_angle)
            if status != Ok:
                raise GdipError(status)

        def fill_path(self, brush: 'Gdiplus.Brush', path: 'Gdiplus.GraphicsPath'):
            """
            Use a brush to fill the interior of a path.
            If a figure in the path is not closed, this method treats the nonclosed figure as if it were closed
            by a straight line that connects the figure's starting and ending points.
            """
            status = GdipFillPath(self, brush, path)
            if status != Ok:
                raise GdipError(status)

        def fill_closed_curve(self, brush: 'Gdiplus.Brush', points: Sequence[PointF | tuple[float, float]],
                            fill_mode: int = FillModeAlternate, tension: float = 0.5):
            """
            Create a closed cardinal spline from an array of points and use a brush to fill the interior of the spline.
            """
            if not points:
                return
            array = (PointF * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            if fill_mode != FillModeAlternate or tension != 0.5:
                status = GdipFillClosedCurve2(self, brush, array, len(points), tension, fill_mode)
            else:
                status = GdipFillClosedCurve(self, brush, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def fill_closed_curve_i(self, brush: 'Gdiplus.Brush', points: Sequence[POINT | tuple[int, int]],
                                fill_mode: int = FillModeAlternate, tension: float = 0.5):
            """
            Create a closed cardinal spline from an array of integer points and use a brush to fill the interior of the spline.
            """
            if not points:
                return
            array = (POINT * len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            if fill_mode != FillModeAlternate or tension != 0.5:
                status = GdipFillClosedCurve2I(self, brush, array, len(points), tension, fill_mode)
            else:
                status = GdipFillClosedCurveI(self, brush, array, len(points))
            if status != Ok:
                raise GdipError(status)

        def fill_region(self, brush: 'Gdiplus.Brush', region: 'Gdiplus.Region'):
            """
            Use a brush to fill a specified region.
            """
            status = GdipFillRegion(self, brush, region)
            if status != Ok:
                raise GdipError(status)
            
        def draw_ellipse(self, pen: 'Gdiplus.Pen', rect: RECT | RectF):
            if isinstance(rect, RECT):
                rect = Gdiplus.Rect_to_RectF(rect)
            status = GdipDrawEllipse(self, pen, rect.X, rect.Y, rect.Width, rect.Height)
            if status != Ok:
                raise GdipError(status)

        def draw_ellipse_i(self, pen: 'Gdiplus.Pen', rect: RECT):
            status = GdipDrawEllipseI(self, pen, rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            if status != Ok:
                raise GdipError(status)

        def draw_image(self, image: 'Gdiplus.Image', x: float, y: float):
            status = GdipDrawImage(self, image, x, y)
            if status != Ok:
                raise GdipError(status)

        def draw_image_i(self, image: 'Gdiplus.Image', x: int, y: int):
            """
            Draw an image at a specified location using integer coordinates.
            """
            status = GdipDrawImageI(self, image, x, y)
            if status != Ok:
                raise GdipError(status)

        def draw_image_rect(self, image: 'Gdiplus.Image', x: float, y: float, width: float, height: float):
            status = GdipDrawImageRect(self, image, x, y, width, height)
            if status != Ok:
                raise GdipError(status)

        def draw_image_rect_i(self, image: 'Gdiplus.Image', x: int, y: int, width: int, height: int):
            """
            Draw an image using integer coordinates.
            """
            status = GdipDrawImageRectI(self, image, x, y, width, height)
            if status != Ok:
                raise GdipError(status)

        def draw_image_points(self, image: 'Gdiplus.Image', dest_points: Sequence[PointF | tuple[float, float]]):
            """
            Draw an image using an array of destination points.
            """
            if not dest_points:
                return
            array = (PointF * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipDrawImagePoints(self, image, array, len(dest_points))
            if status != Ok:
                raise GdipError(status)

        def draw_image_points_i(self, image: 'Gdiplus.Image', dest_points: Sequence[POINT | tuple[int, int]]):
            """
            Draw an image using an array of integer destination points.
            """
            if not dest_points:
                return
            array = (POINT * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipDrawImagePointsI(self, image, array, len(dest_points))
            if status != Ok:
                raise GdipError(status)

        def draw_image_point_rect(self, image: 'Gdiplus.Image', x: float, y: float,
                                src_x: float, src_y: float, src_width: float, src_height: float,
                                src_unit: int):
            """
            Draw an image at a specified location.
            """
            status = GdipDrawImagePointRect(self, image, x, y, src_x, src_y, src_width, src_height, src_unit)
            if status != Ok:
                raise GdipError(status)

        def draw_image_point_rect_i(self, image: 'Gdiplus.Image', x: int, y: int,
                                    src_x: int, src_y: int, src_width: int, src_height: int,
                                    src_unit: int):
            """
            Draw an image at a specified location using integer coordinates.
            """
            status = GdipDrawImagePointRectI(self, image, x, y, src_x, src_y, src_width, src_height, src_unit)
            if status != Ok:
                raise GdipError(status)

        def draw_image_ex(self, image: 'Gdiplus.Image', source: RECT | RectF, destination: RECT | RectF, unit: int, attributes: TUnion['Gdiplus.ImageAttributes', None]):
            if isinstance(source, RECT):
                source = RectF(source.left, source.top, source.right - source.left, source.bottom - source.top)
            if isinstance(destination, RECT):
                destination = RectF(destination.left, destination.top, destination.right - destination.left, destination.bottom - destination.top)
            status = GdipDrawImageRectRect(self, image, destination.X, destination.Y, destination.Width, destination.Height, source.X, source.Y, source.Width, source.Height, unit, attributes, i_cast(NULL, DrawImageAbort), NULL)
            if status != Ok:
                raise GdipError(status)

        def draw_image_ex_i(self, image: 'Gdiplus.Image', source: RECT, destination: RECT, unit: int, attributes: TUnion['Gdiplus.ImageAttributes', None]):
            """
            Draw an image using integer rectangles.
            """
            status = GdipDrawImageRectRectI(self, image, destination.left, destination.top, destination.right - destination.left, destination.bottom - destination.top, source.left, source.top, source.right - source.left, source.bottom - source.top, unit, attributes, i_cast(NULL, DrawImageAbort), NULL)
            if status != Ok:
                raise GdipError(status)

        def draw_image_points_rect(self, image: 'Gdiplus.Image', dest_points: Sequence[PointF | tuple[float, float]],
                                src_x: float, src_y: float, src_width: float, src_height: float,
                                src_unit: int, attributes: TUnion['Gdiplus.ImageAttributes', None] = None,
                                callback: TUnion[FARPROC, None] = None, callback_data: WT_ADDRLIKE = NULL):
            """
            Draw an image using an array of destination points.
            """
            if not dest_points:
                return
            array = (PointF * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipDrawImagePointsRect(self, image, array, len(dest_points), src_x, src_y, src_width, src_height, src_unit, attributes, callback or i_cast(NULL, DrawImageAbort), callback_data)
            if status != Ok:
                raise GdipError(status)

        def draw_image_points_rect_i(self, image: 'Gdiplus.Image', dest_points: Sequence[POINT | tuple[int, int]],
                                    src_x: int, src_y: int, src_width: int, src_height: int,
                                    src_unit: int, attributes: TUnion['Gdiplus.ImageAttributes', None] = None,
                                    callback: TUnion[FARPROC, None] = None, callback_data: WT_ADDRLIKE = NULL):
            """
            Draw an image using an array of integer destination points.
            """
            if not dest_points:
                return
            array = (POINT * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipDrawImagePointsRectI(self, image, array, len(dest_points), src_x, src_y, src_width, src_height, src_unit, attributes, callback or i_cast(NULL, DrawImageAbort), callback_data)
            if status != Ok:
                raise GdipError(status)

        def draw_image_fx(self, image: 'Gdiplus.Image', source: RectF, xform: XFORM | Iterable[float] | Iterable[Iterable[float]],
                          effect: 'Gdiplus.Effect', attributes: 'Gdiplus.ImageAttributes', src_unit: int):
            """
            Draw a portion of an image after applying a specified effect.
            """
            if not isinstance(xform, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(xform)
                if len(l) != 6:
                    raise ValueError('Invalid XFORM matrix')
                xform_mem = (FLOAT*6)(*l)
                xform = i_cast(xform_mem, PTR(XFORM)).contents
            else:
                xform = byref(xform)
            status = GdipDrawImageFX(self, image, byref(source), xform, effect, attributes, src_unit)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_dest_point(self, metafile: 'Gdiplus.Metafile', dest_point: PointF,
                                        callback: FARPROC, callback_data: WT_ADDRLIKE = NULL,
                                        attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile.
            """
            status = GdipEnumerateMetafileDestPoint(self, metafile, byref(dest_point), callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_dest_point_i(self, metafile: 'Gdiplus.Metafile', dest_point: POINT,
                                            callback: FARPROC, callback_data: WT_ADDRLIKE = NULL,
                                            attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile using an integer point.
            """
            status = GdipEnumerateMetafileDestPointI(self, metafile, byref(dest_point), callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_dest_rect(self, metafile: 'Gdiplus.Metafile', dest_rect: RectF,
                                        callback: FARPROC, callback_data: WT_ADDRLIKE = NULL,
                                        attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile.
            """
            status = GdipEnumerateMetafileDestRect(self, metafile, byref(dest_rect), callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_dest_rect_i(self, metafile: 'Gdiplus.Metafile', dest_rect: RECT,
                                        callback: FARPROC, callback_data: WT_ADDRLIKE = NULL,
                                        attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile using an integer rectangle.
            """
            status = GdipEnumerateMetafileDestRectI(self, metafile, byref(dest_rect), callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_dest_points(self, metafile: 'Gdiplus.Metafile',
                                        dest_points: Sequence[PointF | tuple[float, float]],
                                        callback: FARPROC, callback_data: WT_ADDRLIKE = NULL,
                                        attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile.
            """
            if not dest_points:
                return
            array = (PointF * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipEnumerateMetafileDestPoints(self, metafile, array, len(dest_points), callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_dest_points_i(self, metafile: 'Gdiplus.Metafile',
                                            dest_points: Sequence[POINT | tuple[int, int]],
                                            callback: FARPROC, callback_data: WT_ADDRLIKE = NULL,
                                            attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile using integer points.
            """
            if not dest_points:
                return
            array = (POINT * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipEnumerateMetafileDestPointsI(self, metafile, array, len(dest_points), callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_src_rect_dest_point(self, metafile: 'Gdiplus.Metafile', dest_point: PointF,
                                                src_rect: RectF, src_unit: int, callback: FARPROC,
                                                callback_data: WT_ADDRLIKE = NULL,
                                                attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile.
            """
            status = GdipEnumerateMetafileSrcRectDestPoint(self, metafile, byref(dest_point), byref(src_rect), src_unit, callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_src_rect_dest_point_i(self, metafile: 'Gdiplus.Metafile', dest_point: POINT,
                                                    src_rect: RECT, src_unit: int, callback: FARPROC,
                                                    callback_data: WT_ADDRLIKE = NULL,
                                                    attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile using integer coordinates.
            """
            status = GdipEnumerateMetafileSrcRectDestPointI(self, metafile, byref(dest_point), byref(src_rect), src_unit, callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_src_rect_dest_rect(self, metafile: 'Gdiplus.Metafile', dest_rect: RectF,
                                                src_rect: RectF, src_unit: int, callback: FARPROC,
                                                callback_data: WT_ADDRLIKE = NULL,
                                                attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile.
            """
            status = GdipEnumerateMetafileSrcRectDestRect(self, metafile, byref(dest_rect), byref(src_rect), src_unit, callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_src_rect_dest_rect_i(self, metafile: 'Gdiplus.Metafile', dest_rect: RECT,
                                                    src_rect: RECT, src_unit: int, callback: FARPROC,
                                                    callback_data: WT_ADDRLIKE = NULL,
                                                    attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile using integer rectangles.
            """
            status = GdipEnumerateMetafileSrcRectDestRectI(self, metafile, byref(dest_rect), byref(src_rect), src_unit, callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_src_rect_dest_points(self, metafile: 'Gdiplus.Metafile',
                                                    dest_points: Sequence[PointF | tuple[float, float]],
                                                    src_rect: RectF, src_unit: int, callback: FARPROC,
                                                    callback_data: WT_ADDRLIKE = NULL,
                                                    attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile.
            """
            if not dest_points:
                return
            array = (PointF * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            status = GdipEnumerateMetafileSrcRectDestPoints(self, metafile, array, len(dest_points), byref(src_rect), src_unit, callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def enumerate_metafile_src_rect_dest_points_i(self, metafile: 'Gdiplus.Metafile',
                                                    dest_points: Sequence[POINT | tuple[int, int]],
                                                    src_rect: RECT, src_unit: int, callback: FARPROC,
                                                    callback_data: WT_ADDRLIKE = NULL,
                                                    attributes: TUnion['Gdiplus.ImageAttributes', None] = None):
            """
            Call an application-defined callback function for each record in a specified metafile using integer points.
            """
            if not dest_points:
                return
            array = (POINT * len(dest_points))()
            for i, point in enumerate(dest_points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            status = GdipEnumerateMetafileSrcRectDestPointsI(self, metafile, array, len(dest_points), byref(src_rect), src_unit, callback, callback_data, attributes)
            if status != Ok:
                raise GdipError(status)

        def set_clip_graphics(self, graphics: 'Gdiplus.Graphics', combine_mode: int = CombineModeReplace):
            """
            Update the clipping region of this Graphics object to a region that is the combination of itself
            and the clipping region of another Graphics object.
            """
            status = GdipSetClipGraphics(self, graphics, combine_mode)
            if status != Ok:
                raise GdipError(status)

        def set_clip_rect(self, rect: RectF, combine_mode: int = CombineModeReplace):
            """
            Update the clipping region of this Graphics object to a region that is the combination of itself and a rectangle.
            """
            status = GdipSetClipRect(self, rect.X, rect.Y, rect.Width, rect.Height, combine_mode)
            if status != Ok:
                raise GdipError(status)

        def set_clip_rect_i(self, rect: RECT, combine_mode: int = CombineModeReplace):
            """
            Update the clipping region of this Graphics object to a region that is the combination of itself and a rectangle.
            """
            status = GdipSetClipRectI(self, rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top, combine_mode)
            if status != Ok:
                raise GdipError(status)

        def set_clip_path(self, path: 'Gdiplus.GraphicsPath', combine_mode: int = CombineModeReplace):
            """
            Update the clipping region of this Graphics object to a region that is the combination of itself
            and the region specified by a graphics path.
            """
            status = GdipSetClipPath(self, path, combine_mode)
            if status != Ok:
                raise GdipError(status)

        def set_clip_region(self, region: 'Gdiplus.Region', combine_mode: int = CombineModeReplace):
            """
            Update the clipping region of this Graphics object to a region that is the combination of itself
            and the region specified by a Region object.
            """
            status = GdipSetClipRegion(self, region, combine_mode)
            if status != Ok:
                raise GdipError(status)

        def set_clip_hrgn(self, hrgn: int | HANDLE, combine_mode: int = CombineModeReplace):
            """
            Update the clipping region of this Graphics object to a region that is the combination of itself
            and a Windows Graphics Device Interface (GDI) region.
            """
            status = GdipSetClipHrgn(self, hrgn, combine_mode)
            if status != Ok:
                raise GdipError(status)

        def reset_clip(self):
            """
            Set the clipping region of this Graphics object to an infinite region.
            """
            status = GdipResetClip(self)
            if status != Ok:
                raise GdipError(status)

        def translate_clip(self, dx: float, dy: float):
            """
            Translate the clipping region of this Graphics object.
            """
            status = GdipTranslateClip(self, dx, dy)
            if status != Ok:
                raise GdipError(status)

        def translate_clip_i(self, dx: int, dy: int):
            """
            Translate the clipping region of this Graphics object using integer coordinates.
            """
            status = GdipTranslateClipI(self, dx, dy)
            if status != Ok:
                raise GdipError(status)

        def get_clip(self) -> 'Gdiplus.Region':
            """
            Get the clipping region of this Graphics object.
            """
            region = LPGPREGION()
            status = GdipGetClip(self, byref(region))
            if status != Ok:
                raise GdipError(status)
            return Gdiplus.Region(region.value)

        def get_clip_bounds(self) -> RectF:
            """
            Get a rectangle that encloses the clipping region of this Graphics object.
            """
            rect = RectF()
            status = GdipGetClipBounds(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect

        def get_clip_bounds_i(self) -> Rect:
            """
            Get an integer rectangle that encloses the clipping region of this Graphics object.
            """
            rect = Rect()
            status = GdipGetClipBoundsI(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect

        def is_clip_empty(self) -> bool:
            """
            Determine whether the clipping region of this Graphics object is empty.
            """
            result = BOOL()
            status = GdipIsClipEmpty(self, byref(result))
            if status != Ok:
                raise GdipError(status)
            return bool(result.value)

        def get_visible_clip_bounds(self) -> RectF:
            """
            Get a rectangle that encloses the visible clipping region of this Graphics object.
            The visible clipping region is the intersection of the clipping region of this Graphics object
            and the clipping region of the window.
            """
            rect = RectF()
            status = GdipGetVisibleClipBounds(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect

        def get_visible_clip_bounds_i(self) -> Rect:
            """
            Get an integer rectangle that encloses the visible clipping region of this Graphics object.
            The visible clipping region is the intersection of the clipping region of this Graphics object
            and the clipping region of the window.
            """
            rect = Rect()
            status = GdipGetVisibleClipBoundsI(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect

        def is_visible_clip_empty(self) -> bool:
            """
            Determine whether the visible clipping region of this Graphics object is empty.
            The visible clipping region is the intersection of the clipping region of this Graphics object
            and the clipping region of the window.
            """
            result = BOOL()
            status = GdipIsVisibleClipEmpty(self, byref(result))
            if status != Ok:
                raise GdipError(status)
            return bool(result.value)

        def is_visible_point(self, x: float, y: float) -> bool:
            """
            Determine whether the specified point is inside the visible clipping region of this Graphics object.
            The visible clipping region is the intersection of the clipping region of this Graphics object
            and the clipping region of the window.
            """
            result = BOOL()
            status = GdipIsVisiblePoint(self, x, y, byref(result))
            if status != Ok:
                raise GdipError(status)
            return bool(result.value)

        def is_visible_point_i(self, x: int, y: int) -> bool:
            """
            Determine whether the specified integer point is inside the visible clipping region of this Graphics object.
            The visible clipping region is the intersection of the clipping region of this Graphics object
            and the clipping region of the window.
            """
            result = BOOL()
            status = GdipIsVisiblePointI(self, x, y, byref(result))
            if status != Ok:
                raise GdipError(status)
            return bool(result.value)

        def is_visible_rect(self, x: float, y: float, width: float, height: float) -> bool:
            """
            Determine whether the specified rectangle intersects the visible clipping region of this Graphics object.
            The visible clipping region is the intersection of the clipping region of this Graphics object
            and the clipping region of the window.
            """
            result = BOOL()
            status = GdipIsVisibleRect(self, x, y, width, height, byref(result))
            if status != Ok:
                raise GdipError(status)
            return bool(result.value)

        def is_visible_rect_i(self, x: int, y: int, width: int, height: int) -> bool:
            """
            Determine whether the specified integer rectangle intersects the visible clipping region of this Graphics object.
            The visible clipping region is the intersection of the clipping region of this Graphics object
            and the clipping region of the window.
            """
            result = BOOL()
            status = GdipIsVisibleRectI(self, x, y, width, height, byref(result))
            if status != Ok:
                raise GdipError(status)
            return bool(result.value)

        def save(self) -> int:
            """
            Save the current state (transformations, clipping region, and quality settings) of this Graphics object.
            You can restore the state later by calling the `restore` method.
            """
            state = GraphicsState()
            status = GdipSaveGraphics(self, byref(state))
            if status != Ok:
                raise GdipError(status)
            return state.value

        def restore(self, state: int):
            """
            Set the state of this Graphics object to the state stored by a previous call to the `save` method.
            """
            status = GdipRestoreGraphics(self, state)
            if status != Ok:
                raise GdipError(status)

        def begin_container(self, dstrect: RectF, srcrect: RectF, unit: int) -> int:
            """
            Begin a new graphics container.
            """
            state = GraphicsContainer()
            status = GdipBeginContainer(self, byref(dstrect), byref(srcrect), unit, byref(state))
            if status != Ok:
                raise GdipError(status)
            return state.value

        def begin_container_i(self, dstrect: RECT, srcrect: RECT, unit: int) -> int:
            """
            Begin a new graphics container using integer rectangles.
            """
            state = GraphicsContainer()
            status = GdipBeginContainerI(self, byref(dstrect), byref(srcrect), unit, byref(state))
            if status != Ok:
                raise GdipError(status)
            return state.value

        def begin_container_2(self) -> int:
            """
            Begin a new graphics container.
            """
            state = GraphicsContainer()
            status = GdipBeginContainer2(self, byref(state))
            if status != Ok:
                raise GdipError(status)
            return state.value

        def end_container(self, state: int):
            """
            Close a graphics container that was previously opened by the `begin_container` method.
            """
            status = GdipEndContainer(self, state)
            if status != Ok:
                raise GdipError(status)

        def add_metafile_comment(self, data: bytes | WT_ADDRLIKE | str, size: int = None):
            """
            Add a comment to a metafile.
            """
            if isinstance(data, str):
                data = bytes(create_unicode_buffer(data))
            if isinstance(data, (bytes, bytearray)):
                size = len(data)
                buffer = (BYTE * size)(*data)
                status = GdipComment(self, size, buffer)
            else:
                status = GdipComment(self, size, data)
            if status != Ok:
                raise GdipError(status)

        @property
        def pixel_offset_mode(self) -> int:
            pixelOffsetMode = PixelOffsetMode()
            status = GdipGetPixelOffsetMode(self, byref(pixelOffsetMode))
            if status != Ok:
                raise GdipError(status)
            return pixelOffsetMode.value

        @pixel_offset_mode.setter
        def pixel_offset_mode(self, pixel_offset_mode: int):
            status = GdipSetPixelOffsetMode(self, pixel_offset_mode)
            if status != Ok:
                raise GdipError(status)
            
    class Font(Handle):
        """
        The GDI+ font.
        """
        
        @classmethod
        def create(cls, family: 'Gdiplus.FontFamily', em: int, style: int, unit: int) -> 'Gdiplus.Font':
            """
            Create the GDI+ font from GDI+ font family, size in EM, font style and unit enumeration.
            """
            font = LPGPFONT()
            status = GdipCreateFont(family, em, style, unit, byref(font))
            if status != Ok:
                raise GdipError(status)
            return cls(font.value)
        
        @classmethod
        def from_dc(cls, dc: int | HANDLE) -> 'Gdiplus.Font':
            """
            Create the GDI+ font from `win.abs.core.handle.DC` or `HDC`.
            """
            font = LPGPFONT()
            status = GdipCreateFontFromDC(dc, byref(font))
            if status != Ok:
                raise GdipError(status)
            return cls(font.value)
        
        @classmethod
        def from_font(cls, font: int | HANDLE, dc: int | HANDLE | None = None) -> 'Gdiplus.Font':
            """
            Create the GDI+ font from `win.abs.core.handle.Font` or `HFONT`.
            """
            if dc is None:
                dc = DC.create_compatible(None)
            if not isinstance(font, GDIObjectHandle):
                font = GDIObjectHandle.foreign_owner(font)
            lf = font.object
            font = LPGPFONT()
            status = GdipCreateFontFromLogfontW(dc, lf.ref(), byref(font))
            if status != Ok:
                raise GdipError(status)
            return cls(font.value)
        
        @classmethod
        def indirect(cls, logfont: LOGFONTW) -> 'Gdiplus.Font':
            """
            Create the GDI+ font indirectly from `LOGFONTW`.
            """
            font = LPGPFONT()
            with DC.create_compatible(None) as dc:
                status = GdipCreateFontFromLogfontW(dc, logfont.ref(), byref(font))
            if status != Ok:
                raise GdipError(status)
            return cls(font.value)
        
        def close(self):
            status = GdipDeleteFont(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True
            
        def clone(self) -> 'Gdiplus.Font':
            """
            Clone the GDI+ font.
            """
            font = LPGPFONT()
            status = GdipCloneFont(self, byref(font))
            if status != Ok:
                raise GdipError(status)
            return self.__class__(font.value)
        
        @property
        def size(self) -> float:
            size = FLOAT()
            status = GdipGetFontSize(self, byref(size))
            if status != Ok:
                raise GdipError(status)
            return size.value
        
        @property
        def style(self) -> int:
            style = INT()
            status = GdipGetFontStyle(self, byref(style))
            if status != Ok:
                raise GdipError(status)
            return style.value
        
        @property
        def unit(self) -> int:
            unit = Unit()
            status = GdipGetFontUnit(self, byref(unit))
            if status != Ok:
                raise GdipError(status)
            return unit.value
        
        def font_height_for_dpi(self, dpi: float) -> float:
            """
            Get the GDI+ font height for given DPI.
            """
            height = FLOAT()
            status = GdipGetFontHeightGivenDPI(self, dpi, byref(height))
            if status != Ok:
                raise GdipError(status)
            return height.value
        
        def font_height(self, graphics: 'Gdiplus.Graphics') -> float:
            """
            Get the GDI+ font height for given graphics.
            """
            height = FLOAT()
            status = GdipGetFontHeight(self, graphics, byref(height))
            if status != Ok:
                raise GdipError(status)
            return height.value
        
        def logfont(self, graphics: TUnion['Gdiplus.Graphics', None] = None) -> Logfont:
            """
            Get the `LOGFONTW` from GDI+ font.
            """
            if graphics is None:
                with DC.create_compatible(None) as dc:
                    with Gdiplus.Graphics.create(dc) as graphics:
                        return self.logfont(graphics)
            else:
                logfont = Logfont()
                status = GdipGetLogFontW(self, graphics, logfont.ref())
                if status != Ok:
                    raise GdipError(status)
                return logfont
            
        @property
        def family(self) -> 'Gdiplus.FontFamily':
            family = LPGPFONTFAMILY()
            status = GdipGetFamily(self, byref(family))
            if status != Ok:
                raise GdipError(status)
            return Gdiplus.FontFamily(family.value)
            
    class FontFamily(Handle):
        """
        The GDI+ font family.
        """
        
        @classmethod
        def serif(cls) -> 'Gdiplus.FontFamily':
            family = LPGPFONTFAMILY()
            status = GdipGetGenericFontFamilySerif(byref(family))
            if status != Ok:
                raise GdipError(status)
            return cls(family.value)
        
        @classmethod
        def sans_serif(cls) -> 'Gdiplus.FontFamily':
            family = LPGPFONTFAMILY()
            status = GdipGetGenericFontFamilySansSerif(byref(family))
            if status != Ok:
                raise GdipError(status)
            return cls(family.value)
        
        @classmethod
        def monospace(cls) -> 'Gdiplus.FontFamily':
            family = LPGPFONTFAMILY()
            status = GdipGetGenericFontFamilyMonospace(byref(family))
            if status != Ok:
                raise GdipError(status)
            return cls(family.value)
        
        def close(self):
            status = GdipDeleteFontFamily(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True
            
        def clone(self) -> 'Gdiplus.FontFamily':
            """
            Clone the GDI+ font family.
            """
            family = Gdiplus.FontFamily()
            status = GdipCloneFontFamily(self, byref(family))
            if status != Ok:
                raise GdipError(status)
            return family
        
    class FontCollection(Handle):
        """
        The GDI+ font collection.
        """
        
        @property
        def family_count(self) -> int:
            count = INT()
            status = GdipGetFontCollectionFamilyCount(self, byref(count))
            if status != Ok:
                raise GdipError(status)
            return count.value
        
        @property
        def families(self) -> list['Gdiplus.FontFamily']:
            count = self.family_count
            families = (Gdiplus.FontFamily * count)()
            iUnused = INT()
            status = GdipGetFontCollectionFamilyList(self, count, families, byref(iUnused))
            if status != Ok:
                raise GdipError(status)
            return list(families)
        
    class PrivateFontCollection(FontCollection):
        """
        The GDI+ private font collection.
        """
        
        @classmethod
        def create(cls) -> 'Gdiplus.PrivateFontCollection':
            collection = LPGPFONTCOLLECTION()
            status = GdipNewPrivateFontCollection(byref(collection))
            if status != Ok:
                raise GdipError(status)
            return cls(collection.value)
        
        def close(self):
            status = GdipDeletePrivateFontCollection(byref(self))
            if status != Ok:
                raise GdipError(status)
            self._closed = True
        
        @overload
        def add(self, name: str):
            """
            Add the font file by name into private font collection.
            """
            
        @overload
        def add(self, memory: MemoryIO):
            """
            Add the memory font as `Memory I/O` into private font collection.
            """
        
        @overload
        def add(self, buffer: WT_ADDRLIKE, length: int):
            """
            Add the memory font file by buffer and length into private font collection.
            """
        
        def add(self, *args):
            if len(args) == 1:
                v, = args
                if isinstance(v, MemoryIO):
                    status = GdipPrivateAddMemoryFont(self, v.memory_address+v.memory_position, v.memory_size-v.memory_position)
                else:
                    status = GdipPrivateAddFontFile(self, v)
            else:
                buffer, length = args
                status = GdipPrivateAddMemoryFont(self, buffer, length)
            if status != Ok:
                raise GdipError(status)
            
    class InstalledFontCollection(FontCollection):
        """
        The GDI+ installed font collection.
        """
        
        @classmethod
        def create(cls) -> 'Gdiplus.InstalledFontCollection':
            collection = LPGPFONTCOLLECTION()
            status = GdipNewInstalledFontCollection(byref(collection))
            if status != Ok:
                raise GdipError(status)
            return cls(collection.value)
        
    class Pen(Handle):
        """
        The GDI+ pen.
        """
        @classmethod
        def create(cls, value: Color.IConvertibleColor, width: float = 1.0, unit: int = UnitPixel) -> 'Gdiplus.Pen':
            """
            Create the GDI+ pen from ARGB color, width and unit enumeration.
            """
            pen = LPGPPEN()
            status = GdipCreatePen1(int(value.argb()), width, unit, byref(pen))
            if status != Ok:
                raise GdipError(status)
            return cls(pen.value)
        
        @classmethod
        def from_brush(cls, brush: 'Gdiplus.Brush', width: float = 1.0, unit: int = UnitPixel) -> 'Gdiplus.Pen':
            """
            Create the GDI+ pen from GDI+ brush, width and unit enumeration.
            """
            pen = LPGPPEN()
            status = GdipCreatePen2(brush, width, unit, byref(pen))
            if status != Ok:
                raise GdipError(status)
            return cls(pen.value)
        
        def close(self):
            status = GdipDeletePen(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True
            
        def clone(self) -> 'Gdiplus.Pen':
            """
            Clone the GDI+ pen.
            """
            pen = Gdiplus.Pen()
            status = GdipClonePen(self, byref(pen))
            if status != Ok:
                raise GdipError(status)
            return pen
        
        @property
        def width(self) -> float:
            width = FLOAT()
            status = GdipGetPenWidth(self, byref(width))
            if status != Ok:
                raise GdipError(status)
            return width.value
        
        @width.setter
        def width(self, width: float):
            status = GdipSetPenWidth(self, width)
            if status != Ok:
                raise GdipError(status)
            
        @property
        def unit(self) -> int:
            unit = Unit()
            status = GdipGetPenUnit(self, byref(unit))
            if status != Ok:
                raise GdipError(status)
            return unit.value
        
        @unit.setter
        def unit(self, unit: int):
            status = GdipSetPenUnit(self, unit)
            if status != Ok:
                raise GdipError(status)
            
        @property
        def miter_limit(self) -> float:
            limit = FLOAT()
            status = GdipGetPenMiterLimit(self, byref(limit))
            if status != Ok:
                raise GdipError(status)
            return limit.value
        
        @miter_limit.setter
        def miter_limit(self, miter_limit: float):
            status = GdipSetPenMiterLimit(self, miter_limit)
            if status != Ok:
                raise GdipError(status)
            
        @property
        def mode(self) -> int:
            mode = PenAlignment()
            status = GdipGetPenMode(self, byref(mode))
            if status != Ok:
                raise GdipError(status)
            return mode.value
        
        @mode.setter
        def mode(self, mode: int):
            status = GdipSetPenMode(self, mode)
            if status != Ok:
                raise GdipError(status)
            
        @property
        def color(self) -> Color.ARGB:
            color = DWORD()
            status = GdipGetPenColor(self, byref(color))
            if status != Ok:
                raise GdipError(status)
            return Color.ARGB(color.value)
        
        @color.setter
        def color(self, color: Color.IConvertibleColor):
            status = GdipSetPenColor(self, int(color.argb()))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def fill_type(self) -> int:
            fill_type = PenType()
            status = GdipGetPenFillType(self, byref(fill_type))
            if status != Ok:
                raise GdipError(status)
            return fill_type.value
        
        @property
        def line_join(self) -> int:
            line_join = LineJoin()
            status = GdipGetPenLineJoin(self, byref(line_join))
            if status != Ok:
                raise GdipError(status)
            return line_join.value
        
        @line_join.setter
        def line_join(self, line_join: int):
            status = GdipSetPenLineJoin(self, line_join)
            if status != Ok:
                raise GdipError(status)
        
    class Brush(Handle):
        def clone(self) -> Self:
            brush = LPGPBRUSH()
            status = GdipCloneBrush(self, byref(brush))
            if status != Ok:
                raise GdipError(status)
            return self.__class__(brush.value)
        
        def close(self):
            status = GdipDeleteBrush(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True
            
        @property
        def type(self) -> int:
            brush_type = BrushType()
            status = GdipGetBrushType(self, byref(brush_type))
            if status != Ok:
                raise GdipError(status)
            return brush_type.value
        
    class SolidBrush(Brush):
        @classmethod
        def create(cls, color: Color.IConvertibleColor) -> Self:
            brush = LPGPBRUSH()
            status = GdipCreateSolidFill(int(color.argb()), byref(brush))
            if status != Ok:
                raise GdipError(status)
            return cls(brush.value)
        
        @property
        def color(self) -> Color.ARGB:
            color = DWORD()
            status = GdipGetSolidFillColor(self, byref(color))
            if status != Ok:
                raise GdipError(status)
            return Color.ARGB(status.value)
        
        @color.setter
        def color(self, color: Color.IConvertibleColor):
            status = GdipSetSolidFillColor(self, int(color.argb()))
            if status != Ok:
                raise GdipError(status)
        
    class Image(Handle):
        @classmethod
        def from_stream(cls, stream: io.IOBase | IStream) -> Self:
            if not isinstance(stream, IStream):
                stream = StreamOverIO(stream)
                TlAddRefGuard(stream)
            image = LPGPIMAGE()
            status = GdipLoadImageFromStream(stream.ref(), byref(image))
            if status != Ok:
                raise GdipError(status)
            return cls(image.value)
        
        @classmethod
        def from_file(cls, file: str) -> Self:
            image = LPGPIMAGE()
            status = GdipLoadImageFromFile(file, byref(image))
            if status != Ok:
                raise GdipError(status)
            return cls(image.value)
        
        def close(self):
            status = GdipDisposeImage(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True
            
        @property
        def width(self) -> int:
            width = UINT()
            status = GdipGetImageWidth(self, byref(width))
            if status != Ok:
                raise GdipError(status)
            return width.value
            
        @property
        def height(self) -> int:
            height = UINT()
            status = GdipGetImageHeight(self, byref(height))
            if status != Ok:
                raise GdipError(status)
            return height.value
        
    class Bitmap(Image):
        @classmethod
        def from_hbitmap(cls, hbm: int | HANDLE, palette: int | HANDLE = NULL) -> Self:
            bitmap = LPGPBITMAP()
            status = GdipCreateBitmapFromHBITMAP(hbm, palette, byref(bitmap))
            if status != Ok:
                raise GdipError(status)
            return cls(bitmap.value)

        @classmethod
        def from_hicon(cls, hicon: int | HANDLE) -> Self:
            bitmap = LPGPBITMAP()
            status = GdipCreateBitmapFromHICON(hicon, byref(bitmap))
            if status != Ok:
                raise GdipError(status)
            return cls(bitmap.value)
        
        def clone_area(self, rect: RECT | RectF, format: int) -> Self:
            if isinstance(rect, RECT):
                rect = RectF(rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top)
            bitmap = LPGPBITMAP()
            status = GdipCloneBitmapArea(rect.X, rect.Y, rect.Width, rect.Height, format, self, byref(bitmap))
            if status != Ok:
                raise GdipError(status)
            return self.__class__(bitmap.value)
        
    class StringFormat(Handle):
        @classmethod
        def create(cls, attributes: int, language: int) -> Self:
            format = LPGPSTRINGFORMAT()
            status = GdipCreateStringFormat(attributes, language, byref(format))
            if status != Ok:
                raise GdipError(status)
            return cls(format.value)
        
        @classmethod
        def generic(cls) -> Self:
            format = LPGPSTRINGFORMAT()
            status = GdipStringFormatGetGenericDefault(byref(format))
            if status != Ok:
                raise GdipError(status)
            return cls(format.value)
        
        @classmethod
        def typographic(cls) -> Self:
            format = LPGPSTRINGFORMAT()
            status = GdipStringFormatGetGenericTypographic(byref(format))
            if status != Ok:
                raise GdipError(status)
            return cls(format.value)
        
        def close(self):
            try:
                status = GdipDeleteStringFormat(self)
            except:
                status = Ok
            if status != Ok:
                raise GdipError(status)
            self._closed = True
            
        def clone(self) -> Self:
            format = LPGPSTRINGFORMAT()
            status = GdipCloneStringFormat(self, byref(format))
            if status != Ok:
                raise GdipError(status)
            return self.__class__(format.value)
        
        @property
        def flags(self) -> int:
            flags = INT()
            status = GdipGetStringFormatFlags(self, byref(flags))
            if status != Ok:
                raise GdipError(status)
            return flags.value
        
        @flags.setter
        def flags(self, flags: int):
            status = GdipSetStringFormatFlags(self, flags)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def align(self) -> int:
            align = StringAlignment()
            status = GdipGetStringFormatAlign(self, byref(align))
            if status != Ok:
                raise GdipError(status)
            return align.value
        
        @align.setter
        def align(self, align: int):
            status = GdipSetStringFormatAlign(self, align)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def line_align(self) -> int:
            align = StringAlignment()
            status = GdipGetStringFormatLineAlign(self, byref(align))
            if status != Ok:
                raise GdipError(status)
            return align.value
        
        @line_align.setter
        def line_align(self, line_align: int):
            status = GdipSetStringFormatLineAlign(self, line_align)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def trimming(self) -> int:
            trimming = StringTrimming()
            status = GdipGetStringFormatTrimming(self, byref(trimming))
            if status != Ok:
                raise GdipError(status)
            return trimming.value
        
        @trimming.setter
        def trimming(self, trimming: int):
            status = GdipSetStringFormatTrimming(self, trimming)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def hotkey_prefix(self) -> int:
            hotkey_prefix = INT()
            status = GdipGetStringFormatHotkeyPrefix(self, byref(hotkey_prefix))
            if status != Ok:
                raise GdipError(status)
            return hotkey_prefix.value
        
        @hotkey_prefix.setter
        def hotkey_prefix(self, hotkey_prefix: int):
            status = GdipSetStringFormatHotkeyPrefix(self, hotkey_prefix)
            if status != Ok:
                raise GdipError(status)
            
    class ImageAttributes(Handle):
        @classmethod
        def create(cls) -> Self:
            attributes = LPGPIMAGEATTRIBUTES()
            status = GdipCreateImageAttributes(byref(attributes))
            if status != Ok:
                raise GdipError(status)
            return cls(attributes.value)
        
        def close(self):
            status = GdipDisposeImageAttributes(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True
            
        def reset(self, adjust: int = ColorAdjustTypeAny):
            status = GdipResetImageAttributes(self, adjust)
            if status != Ok:
                raise GdipError(status)
            
        def set_color_matrix(self, grayscale: ColorMatrix | Iterable[float] | Iterable[Iterable[float]] | None, color: ColorMatrix | Iterable[float] | Iterable[Iterable[float]] | None, adjust: int = ColorAdjustTypeAny, flags: int = ColorMatrixFlagsDefault, enable_flag: bool = True):
            if grayscale is not None:
                if not isinstance(grayscale, ColorMatrix):
                    l = []
                    def recursive(u):
                        try:
                            for x in u:
                                recursive(x)
                        except:
                            l.append(u)
                    recursive(grayscale)
                    if len(l) != 5*5:
                        raise ValueError('Invalid grayscale matrix')
                    grayscale_mem = (FLOAT*(5*5))(*l)
                    grayscale = i_cast(grayscale_mem, PTR(ColorMatrix)).contents
            if color is not None:
                if not isinstance(color, ColorMatrix):
                    l = []
                    def recursive(u):
                        try:
                            for x in u:
                                recursive(x)
                        except:
                            l.append(u)
                    recursive(color)
                    if len(l) != 5*5:
                        raise ValueError('Invalid color matrix')
                    color_mem = (FLOAT*(5*5))(*l)
                    color = i_cast(color_mem, PTR(ColorMatrix)).contents
            status = GdipSetImageAttributesColorMatrix(self, adjust, enable_flag, color.ref() if color else NULL, grayscale.ref() if grayscale else NULL, flags)
            if status != Ok:
                raise GdipError(status)
    
    class PathGradientBrush(Brush):
        """
        The GDI+ path gradient brush.
        """
    
        @classmethod
        def create(cls, points: Sequence[PointF | tuple[float, float]], wrap_mode: int = WrapModeClamp) -> Self:
            """
            Create the GDI+ path gradient brush from an array of points and the wrap mode.
            """
            array = (PointF*len(points))()
            for i, point in enumerate(points):
                if isinstance(point, PointF):
                    array[i] = point
                else:
                    array[i] = PointF(point[0], point[1])
            gradient = LPGPPATHGRADIENT()
            status = GdipCreatePathGradient(array, len(points), wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @classmethod
        def create_from_points_i(cls, points: Sequence[POINT | int], count: int, wrap_mode: int = WrapModeClamp) -> Self:
            """
            Create the GDI+ path gradient brush based on an array of integer points.
            """
            array = (POINT*len(points))()
            for i, point in enumerate(points):
                if isinstance(point, POINT):
                    array[i] = point
                else:
                    array[i] = POINT(point[0], point[1])
            gradient = LPGPPATHGRADIENT()
            status = GdipCreatePathGradientI(array, count, wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @classmethod
        def from_path(cls, path: 'Gdiplus.GraphicsPath') -> Self:
            """
            Create the GDI+ path gradient brush based on a GraphicsPath object.
            """
            gradient = LPGPPATHGRADIENT()
            status = GdipCreatePathGradientFromPath(path, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @property
        def center_color(self) -> Color.ARGB:
            color = DWORD()
            status = GdipGetPathGradientCenterColor(self, byref(color))
            if status != Ok:
                raise GdipError(status)
            return Color.ARGB(color.value)
        
        @center_color.setter
        def center_color(self, color: Color.IConvertibleColor):
            status = GdipSetPathGradientCenterColor(self, int(color.argb()))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def surround_colors(self) -> list[Color.ARGB]:
            count = self.surround_color_count
            colors = (DWORD * count)()
            count_ref = INT(count)
            status = GdipGetPathGradientSurroundColorsWithCount(self, colors, byref(count_ref))
            if status != Ok:
                raise GdipError(status)
            return [Color.ARGB(colors[i]) for i in range(count_ref.value)]
        
        @surround_colors.setter
        def surround_colors(self, surround_colors: Sequence[Color.IColor]):
            count = len(surround_colors)
            arr = (DWORD * count)(*[int(c.argb()) for c in surround_colors])
            count_ref = INT(count)
            status = GdipSetPathGradientSurroundColorsWithCount(self, arr, byref(count_ref))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def path(self) -> 'Gdiplus.GraphicsPath':
            path = LPGPPATH()
            status = GdipGetPathGradientPath(self, byref(path))
            if status != Ok:
                raise GdipError(status)
            return Gdiplus.GraphicsPath(path.value)
        
        @path.setter
        def path(self, path: 'Gdiplus.GraphicsPath'):
            status = GdipSetPathGradientPath(self, path)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def center_point(self) -> PointF:
            point = PointF()
            status = GdipGetPathGradientCenterPoint(self, byref(point))
            if status != Ok:
                raise GdipError(status)
            return point
        
        @center_point.setter
        def center_point(self, point: PointF):
            status = GdipSetPathGradientCenterPoint(self, byref(point))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def center_point_i(self) -> POINT:
            point = POINT()
            status = GdipGetPathGradientCenterPointI(self, byref(point))
            if status != Ok:
                raise GdipError(status)
            return point
        
        @center_point_i.setter
        def center_point_i(self, point: POINT):
            status = GdipSetPathGradientCenterPointI(self, byref(point))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def rect(self) -> RectF:
            rect = RectF()
            status = GdipGetPathGradientRect(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect
        
        @property
        def rect_i(self) -> Rect:
            rect = Rect()
            status = GdipGetPathGradientRectI(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect
        
        @property
        def point_count(self) -> int:
            count = INT()
            status = GdipGetPathGradientPointCount(self, byref(count))
            if status != Ok:
                raise GdipError(status)
            return count.value
        
        @property
        def surround_color_count(self) -> int:
            count = INT()
            status = GdipGetPathGradientSurroundColorCount(self, byref(count))
            if status != Ok:
                raise GdipError(status)
            return count.value
        
        @property
        def gamma_correction(self) -> bool:
            use_gamma = BOOL()
            status = GdipGetPathGradientGammaCorrection(self, byref(use_gamma))
            if status != Ok:
                raise GdipError(status)
            return bool(use_gamma.value)
        
        @gamma_correction.setter
        def gamma_correction(self, use_gamma_correction: bool):
            status = GdipSetPathGradientGammaCorrection(self, BOOL(use_gamma_correction))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def blend_count(self) -> int:
            count = INT()
            status = GdipGetPathGradientBlendCount(self, byref(count))
            if status != Ok:
                raise GdipError(status)
            return count.value
        
        @property
        def blend(self) -> tuple[list[float], list[float]]:
            count = self.blend_count
            blend = (REAL * count)()
            positions = (REAL * count)()
            status = GdipGetPathGradientBlend(self, blend, positions, count)
            if status != Ok:
                raise GdipError(status)
            return [blend[i] for i in range(count)], [positions[i] for i in range(count)]
        
        @blend.setter
        def blend(self, blend: Sequence[Sequence[float]]):
            if len(blend[0]) != len(blend[1]): raise ValueError('Invalid arguments: incompatible lengths.')
            blend_arr = (REAL * len(blend[0]))(*blend[0])
            positions_arr = (REAL * len(blend[1]))(*blend[1])
            status = GdipSetPathGradientBlend(self, blend_arr, positions_arr, len(blend[0]))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def preset_blend_count(self) -> int:
            count = INT()
            status = GdipGetPathGradientPresetBlendCount(self, byref(count))
            if status != Ok:
                raise GdipError(status)
            return count.value
        
        @property
        def preset_blend(self) -> tuple[list[Color.ARGB], list[float]]:
            count = self.preset_blend_count
            blend = (DWORD * count)()
            positions = (REAL * count)()
            status = GdipGetPathGradientPresetBlend(self, blend, positions, count)
            if status != Ok:
                raise GdipError(status)
            return [Color.ARGB(blend[i]) for i in range(count)], [positions[i] for i in range(count)]
        
        @preset_blend.setter
        def preset_blend(self, preset_blend: Sequence[Sequence[Color.IColor | float]]):
            if len(preset_blend[0]) != len(preset_blend[1]): raise ValueError('Invalid arguments: incompatible lengths.')
            blend_arr = (DWORD * len(preset_blend[0]))(*[int(c.argb()) for c in preset_blend[0]])
            positions_arr = (REAL * len(preset_blend[1]))(*preset_blend[1])
            status = GdipSetPathGradientPresetBlend(self, blend_arr, positions_arr, count)
            if status != Ok:
                raise GdipError(status)
        
        def set_blend_bell_shape(self, blend_bell_shape: float | Sequence[float]):
            if isinstance(blend_bell_shape, float):
                scale = 1.0
                focus = blend_bell_shape
            else:
                if len(blend_bell_shape) != 2:
                    raise ValueError('Invalid argument: invalid length.')
                focus, scale = blend_bell_shape
            status = GdipSetPathGradientSigmaBlend(self, focus, scale)
            if status != Ok:
                raise GdipError(status)
        
        def set_blend_triangular_shape(self, blend_triangular_shape: float | Sequence[float]):
            if isinstance(blend_triangular_shape, float):
                scale = 1.0
                focus = blend_triangular_shape
            else:
                if len(blend_triangular_shape) != 2:
                    raise ValueError('Invalid argument: invalid length.')
                focus, scale = blend_triangular_shape
            status = GdipSetPathGradientLinearBlend(self, focus, scale)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def wrap_mode(self) -> int:
            wrapmode = WrapMode()
            status = GdipGetPathGradientWrapMode(self, byref(wrapmode))
            if status != Ok:
                raise GdipError(status)
            return wrapmode.value
        
        @wrap_mode.setter
        def wrap_mode(self, wrap_mode: int):
            status = GdipSetPathGradientWrapMode(self, wrap_mode)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def transform(self) -> tuple[float, float, float, float, float, float]:
            transform = (FLOAT*6)()
            status = GdipGetPathGradientTransform(self, transform)
            if status != Ok:
                raise GdipError(status)
            return tuple(transform)
        
        @transform.setter
        def transform(self, transform: XFORM | Iterable[float] | Iterable[Iterable[float]]):
            if not isinstance(transform, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(transform)
                if len(l) != 6:
                    raise ValueError('Invalid transform matrix')
                transform_mem = (FLOAT*6)(*l)
                transform = i_cast(transform_mem, PTR(XFORM)).contents
            else:
                transform = byref(transform)
            status = GdipSetPathGradientTransform(self, transform)
            if status != Ok:
                raise GdipError(status)
        
        def reset_transform(self):
            status = GdipResetPathGradientTransform(self)
            if status != Ok:
                raise GdipError(status)
        
        def multiply_transform(self, matrix: XFORM | Iterable[float] | Iterable[Iterable[float]], order: int = MatrixOrderPrepend):
            if not isinstance(matrix, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(matrix)
                if len(l) != 6:
                    raise ValueError('Invalid matrix')
                matrix_mem = (FLOAT*6)(*l)
                matrix = i_cast(matrix_mem, PTR(XFORM)).contents
            else:
                matrix = byref(matrix)
            status = GdipMultiplyPathGradientTransform(self, matrix, order)
            if status != Ok:
                raise GdipError(status)
        
        def translate_transform(self, dx: float, dy: float, order: int = MatrixOrderPrepend):
            status = GdipTranslatePathGradientTransform(self, dx, dy, order)
            if status != Ok:
                raise GdipError(status)
        
        def scale_transform(self, sx: float, sy: float, order: int = MatrixOrderPrepend):
            status = GdipScalePathGradientTransform(self, sx, sy, order)
            if status != Ok:
                raise GdipError(status)
        
        def rotate_transform(self, angle: float, order: int = MatrixOrderPrepend):
            status = GdipRotatePathGradientTransform(self, angle, order)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def focus_scales(self) -> tuple[float, float]:
            x_scale = REAL()
            y_scale = REAL()
            status = GdipGetPathGradientFocusScales(self, byref(x_scale), byref(y_scale))
            if status != Ok:
                raise GdipError(status)
            return x_scale.value, y_scale.value
        
        @focus_scales.setter
        def focus_scales(self, scales: tuple[float, float]):
            x_scale, y_scale = scales
            status = GdipSetPathGradientFocusScales(self, x_scale, y_scale)
            if status != Ok:
                raise GdipError(status)
    
    class LinearGradientBrush(Brush):
        """
        The GDI+ linear gradient brush.
        """
    
        @classmethod
        def create(cls, point1: PointF | tuple[float, float], point2: PointF | tuple[float, float],
                   color1: Color.IConvertibleColor, color2: Color.IConvertibleColor, wrap_mode: int = WrapModeTileFlipXY) -> Self:
            """
            Create the GDI+ linear gradient brush from a set of boundary points and boundary colors.
            """
            if not isinstance(point1, PointF):
                point1 = PointF(point1[0], point1[1])
            if not isinstance(point2, PointF):
                point2 = PointF(point2[0], point2[1])
            gradient = LPGPLINEGRADIENT()
            status = GdipCreateLineBrush(byref(point1), byref(point2), int(color1.argb()), int(color2.argb()), wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @classmethod
        def create_i(cls, point1: POINT | tuple[int, int], point2: POINT | tuple[int, int],
                     color1: Color.IConvertibleColor, color2: Color.IConvertibleColor, wrap_mode: int = WrapModeTileFlipXY) -> Self:
            """
            Create the GDI+ linear gradient brush from a set of integer boundary points and boundary colors.
            """
            if not isinstance(point1, POINT):
                point1 = POINT(point1[0], point1[1])
            if not isinstance(point2, POINT):
                point2 = POINT(point2[0], point2[1])
            gradient = LPGPLINEGRADIENT()
            status = GdipCreateLineBrushI(byref(point1), byref(point2), int(color1.argb()), int(color2.argb()), wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @classmethod
        def from_rect(cls, rect: RectF, color1: Color.IConvertibleColor, color2: Color.IConvertibleColor,
                      mode: int, wrap_mode: int = WrapModeClamp) -> Self:
            """
            Create the GDI+ linear gradient brush based on a rectangle and mode of direction.
            """
            gradient = LPGPLINEGRADIENT()
            status = GdipCreateLineBrushFromRect(byref(rect), int(color1.argb()), int(color2.argb()), mode, wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @classmethod
        def from_rect_i(cls, rect: Rect, color1: Color.IConvertibleColor, color2: Color.IConvertibleColor,
                        mode: int, wrap_mode: int = WrapModeClamp) -> Self:
            """
            Create the GDI+ linear gradient brush based on an integer rectangle and mode of direction.
            """
            gradient = LPGPLINEGRADIENT()
            status = GdipCreateLineBrushFromRectI(byref(rect), int(color1.argb()), int(color2.argb()), mode, wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @classmethod
        def from_rect_with_angle(cls, rect: RectF, color1: Color.IConvertibleColor, color2: Color.IConvertibleColor,
                                 angle: float, is_angle_scalable: bool = False, wrap_mode: int = WrapModeClamp) -> Self:
            """
            Create the GDI+ linear gradient brush from a rectangle and angle of direction.
            """
            gradient = LPGPLINEGRADIENT()
            status = GdipCreateLineBrushFromRectWithAngle(byref(rect), int(color1.argb()), int(color2.argb()), angle, BOOL(is_angle_scalable), wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @classmethod
        def from_rect_with_angle_i(cls, rect: Rect, color1: Color.IConvertibleColor, color2: Color.IConvertibleColor,
                                   angle: float, is_angle_scalable: bool = False, wrap_mode: int = WrapModeClamp) -> Self:
            """
            Create the GDI+ linear gradient brush from an integer rectangle and angle of direction.
            """
            gradient = LPGPLINEGRADIENT()
            status = GdipCreateLineBrushFromRectWithAngleI(byref(rect), int(color1.argb()), int(color2.argb()), angle, BOOL(is_angle_scalable), wrap_mode, byref(gradient))
            if status != Ok:
                raise GdipError(status)
            return cls(gradient.value)
        
        @property
        def linear_colors(self) -> tuple[Color.ARGB, Color.ARGB]:
            colors = (DWORD * 2)()
            status = GdipGetLineColors(self, colors)
            if status != Ok:
                raise GdipError(status)
            return Color.ARGB(colors[0]), Color.ARGB(colors[1])
        
        @linear_colors.setter
        def linear_colors(self, colors: Sequence[Color.IColor]):
            if len(colors) != 2:
                raise ValueError('Invalid argument: expected exactly two colors.')
            status = GdipSetLineColors(self, int(colors[0].argb()), int(colors[1].argb()))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def rect(self) -> RectF:
            rect = RectF()
            status = GdipGetLineRect(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect
        
        @property
        def rect_i(self) -> Rect:
            rect = Rect()
            status = GdipGetLineRectI(self, byref(rect))
            if status != Ok:
                raise GdipError(status)
            return rect
        
        @property
        def gamma_correction(self) -> bool:
            use_gamma = BOOL()
            status = GdipGetLineGammaCorrection(self, byref(use_gamma))
            if status != Ok:
                raise GdipError(status)
            return bool(use_gamma.value)
        
        @gamma_correction.setter
        def gamma_correction(self, use_gamma_correction: bool):
            status = GdipSetLineGammaCorrection(self, BOOL(use_gamma_correction))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def blend_count(self) -> int:
            count = INT()
            status = GdipGetLineBlendCount(self, byref(count))
            if status != Ok:
                raise GdipError(status)
            return count.value
        
        @property
        def blend(self) -> tuple[list[float], list[float]]:
            count = self.blend_count
            blend = (REAL * count)()
            positions = (REAL * count)()
            status = GdipGetLineBlend(self, blend, positions, count)
            if status != Ok:
                raise GdipError(status)
            return [blend[i] for i in range(count)], [positions[i] for i in range(count)]
        
        @blend.setter
        def blend(self, blend: Sequence[Sequence[float]]):
            if len(blend[0]) != len(blend[1]): raise ValueError('Invalid arguments: incompatible lengths.')
            blend_arr = (REAL * len(blend[0]))(*blend[0])
            positions_arr = (REAL * len(blend[1]))(*blend[1])
            status = GdipSetLineBlend(self, blend_arr, positions_arr, len(blend[0]))
            if status != Ok:
                raise GdipError(status)
        
        @property
        def preset_blend_count(self) -> int:
            count = INT()
            status = GdipGetLinePresetBlendCount(self, byref(count))
            if status != Ok:
                raise GdipError(status)
            return count.value
        
        @property
        def preset_blend(self) -> tuple[list[Color.ARGB], list[float]]:
            count = self.preset_blend_count
            blend = (DWORD * count)()
            positions = (REAL * count)()
            status = GdipGetLinePresetBlend(self, blend, positions, count)
            if status != Ok:
                raise GdipError(status)
            return [Color.ARGB(blend[i]) for i in range(count)], [positions[i] for i in range(count)]
        
        @preset_blend.setter
        def preset_blend(self, preset_blend: Sequence[Sequence[Color.IColor | float]]):
            if len(preset_blend[0]) != len(preset_blend[1]): raise ValueError('Invalid arguments: incompatible lengths.')
            blend_arr = (DWORD * len(preset_blend[0]))(*[int(c.argb()) for c in preset_blend[0]])
            positions_arr = (REAL * len(preset_blend[1]))(*preset_blend[1])
            status = GdipSetLinePresetBlend(self, blend_arr, positions_arr, len(preset_blend[0]))
            if status != Ok:
                raise GdipError(status)
        
        def set_blend_bell_shape(self, blend_bell_shape: float | Sequence[float]):
            if isinstance(blend_bell_shape, float):
                scale = 1.0
                focus = blend_bell_shape
            else:
                if len(blend_bell_shape) != 2:
                    raise ValueError('Invalid argument: invalid length.')
                focus, scale = blend_bell_shape
            status = GdipSetLineSigmaBlend(self, focus, scale)
            if status != Ok:
                raise GdipError(status)
        
        def set_blend_triangular_shape(self, blend_triangular_shape: float | Sequence[float]):
            if isinstance(blend_triangular_shape, float):
                scale = 1.0
                focus = blend_triangular_shape
            else:
                if len(blend_triangular_shape) != 2:
                    raise ValueError('Invalid argument: invalid length.')
                focus, scale = blend_triangular_shape
            status = GdipSetLineLinearBlend(self, focus, scale)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def wrap_mode(self) -> int:
            wrapmode = WrapMode()
            status = GdipGetLineWrapMode(self, byref(wrapmode))
            if status != Ok:
                raise GdipError(status)
            return wrapmode.value
        
        @wrap_mode.setter
        def wrap_mode(self, wrap_mode: int):
            status = GdipSetLineWrapMode(self, wrap_mode)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def transform(self) -> tuple[float, float, float, float, float, float]:
            transform = (FLOAT*6)()
            status = GdipGetLineTransform(self, transform)
            if status != Ok:
                raise GdipError(status)
            return tuple(transform)
        
        @transform.setter
        def transform(self, transform: XFORM | Iterable[float] | Iterable[Iterable[float]]):
            if not isinstance(transform, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(transform)
                if len(l) != 6:
                    raise ValueError('Invalid transform matrix')
                transform_mem = (FLOAT*6)(*l)
                transform = i_cast(transform_mem, PTR(XFORM)).contents
            else:
                transform = byref(transform)
            status = GdipSetLineTransform(self, transform)
            if status != Ok:
                raise GdipError(status)
        
        def reset_transform(self):
            status = GdipResetLineTransform(self)
            if status != Ok:
                raise GdipError(status)
        
        def multiply_transform(self, matrix: XFORM | Iterable[float] | Iterable[Iterable[float]], order: int = MatrixOrderPrepend):
            if not isinstance(matrix, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(matrix)
                if len(l) != 6:
                    raise ValueError('Invalid matrix')
                matrix_mem = (FLOAT*6)(*l)
                matrix = i_cast(matrix_mem, PTR(XFORM)).contents
            else:
                matrix = byref(matrix)
            status = GdipMultiplyLineTransform(self, matrix, order)
            if status != Ok:
                raise GdipError(status)
        
        def translate_transform(self, dx: float, dy: float, order: int = MatrixOrderPrepend):
            status = GdipTranslateLineTransform(self, dx, dy, order)
            if status != Ok:
                raise GdipError(status)
        
        def scale_transform(self, sx: float, sy: float, order: int = MatrixOrderPrepend):
            status = GdipScaleLineTransform(self, sx, sy, order)
            if status != Ok:
                raise GdipError(status)
        
        def rotate_transform(self, angle: float, order: int = MatrixOrderPrepend):
            status = GdipRotateLineTransform(self, angle, order)
            if status != Ok:
                raise GdipError(status)
    
    class TextureBrush(Brush):
        """
        The GDI+ texture brush.
        """
    
        @classmethod
        def create(cls, image: 'Gdiplus.Image', wrap_mode: int = WrapModeTile) -> Self:
            """
            Create the GDI+ texture brush based on an image and a wrap mode.
            The size of the brush defaults to the size of the image, so the entire image is used by the brush.
            """
            texture = LPGPTEXTURE()
            status = GdipCreateTexture(image, wrap_mode, byref(texture))
            if status != Ok:
                raise GdipError(status)
            return cls(texture.value)
        
        @classmethod
        def create_2(cls, image: 'Gdiplus.Image', wrap_mode: int, dst_x: float, dst_y: float,
                     dst_width: float, dst_height: float) -> Self:
            """
            Create the GDI+ texture brush based on an image, a wrap mode, and a defining set of coordinates.
            """
            texture = LPGPTEXTURE()
            status = GdipCreateTexture2(image, wrap_mode, dst_x, dst_y, dst_width, dst_height, byref(texture))
            if status != Ok:
                raise GdipError(status)
            return cls(texture.value)
        
        @classmethod
        def create_ia(cls, image: 'Gdiplus.Image', image_attributes: 'Gdiplus.ImageAttributes' = NULL,
                      dst_rect: RectF | tuple[float, float, float, float] = None) -> Self:
            """
            Create the GDI+ texture brush based on an image, a defining rectangle, and a set of image properties.
            """
            if not isinstance(dst_rect, RectF):
                dst_rect = RectF(dst_rect[0], dst_rect[1], dst_rect[2], dst_rect[3])
            texture = LPGPTEXTURE()
            status = GdipCreateTextureIA(image, image_attributes, dst_rect.X, dst_rect.Y, dst_rect.Width, dst_rect.Height, byref(texture))
            if status != Ok:
                raise GdipError(status)
            return cls(texture.value)
        
        @classmethod
        def create_2_i(cls, image: 'Gdiplus.Image', wrap_mode: int, dst_x: int, dst_y: int,
                       dst_width: int, dst_height: int) -> Self:
            """
            Create the GDI+ texture brush based on an image, a wrap mode, and an integer defining set of coordinates.
            """
            texture = LPGPTEXTURE()
            status = GdipCreateTexture2I(image, wrap_mode, dst_x, dst_y, dst_width, dst_height, byref(texture))
            if status != Ok:
                raise GdipError(status)
            return cls(texture.value)
        
        @classmethod
        def create_ia_i(cls, image: 'Gdiplus.Image', image_attributes: 'Gdiplus.ImageAttributes' = NULL,
                        dst_rect: RECT | tuple[int, int, int, int] = None) -> Self:
            """
            Create the GDI+ texture brush based on an image, an integer defining rectangle, and a set of image properties.
            """
            if not isinstance(dst_rect, RECT):
                dst_rect = Rect(dst_rect[0], dst_rect[1], dst_rect[2], dst_rect[3])
            texture = LPGPTEXTURE()
            status = GdipCreateTextureIAI(image, image_attributes, dst_rect.X, dst_rect.Y, dst_rect.Width, dst_rect.Height, byref(texture))
            if status != Ok:
                raise GdipError(status)
            return cls(texture.value)
        
        @property
        def transform(self) -> tuple[float, float, float, float, float, float]:
            transform = (FLOAT*6)()
            status = GdipGetTextureTransform(self, transform)
            if status != Ok:
                raise GdipError(status)
            return tuple(transform)
        
        @transform.setter
        def transform(self, transform: XFORM | Iterable[float] | Iterable[Iterable[float]]):
            if not isinstance(transform, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(transform)
                if len(l) != 6:
                    raise ValueError('Invalid transform matrix')
                transform_mem = (FLOAT*6)(*l)
                transform = i_cast(transform_mem, PTR(XFORM)).contents
            else:
                transform = byref(transform)
            status = GdipSetTextureTransform(self, transform)
            if status != Ok:
                raise GdipError(status)
        
        def reset_transform(self):
            status = GdipResetTextureTransform(self)
            if status != Ok:
                raise GdipError(status)
        
        def multiply_transform(self, matrix: XFORM | Iterable[float] | Iterable[Iterable[float]], order: int = MatrixOrderPrepend):
            if not isinstance(matrix, XFORM):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(matrix)
                if len(l) != 6:
                    raise ValueError('Invalid matrix')
                matrix_mem = (FLOAT*6)(*l)
                matrix = i_cast(matrix_mem, PTR(XFORM)).contents
            else:
                matrix = byref(matrix)
            status = GdipMultiplyTextureTransform(self, matrix, order)
            if status != Ok:
                raise GdipError(status)
        
        def translate_transform(self, dx: float, dy: float, order: int = MatrixOrderPrepend):
            status = GdipTranslateTextureTransform(self, dx, dy, order)
            if status != Ok:
                raise GdipError(status)
        
        def scale_transform(self, sx: float, sy: float, order: int = MatrixOrderPrepend):
            status = GdipScaleTextureTransform(self, sx, sy, order)
            if status != Ok:
                raise GdipError(status)
        
        def rotate_transform(self, angle: float, order: int = MatrixOrderPrepend):
            status = GdipRotateTextureTransform(self, angle, order)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def wrap_mode(self) -> int:
            wrapmode = WrapMode()
            status = GdipGetTextureWrapMode(self, byref(wrapmode))
            if status != Ok:
                raise GdipError(status)
            return wrapmode.value
        
        @wrap_mode.setter
        def wrap_mode(self, wrap_mode: int):
            status = GdipSetTextureWrapMode(self, wrap_mode)
            if status != Ok:
                raise GdipError(status)
        
        @property
        def image(self) -> 'Gdiplus.Image':
            image = LPGPIMAGE()
            status = GdipGetTextureImage(self, byref(image))
            if status != Ok:
                raise GdipError(status)
            return Gdiplus.Image(image.value)
    
    class HatchBrush(Brush):
        ...
        
    class Icon(Handle):
        ...
        
    class Region(Handle):
        ...
        
    class GraphicsPath(Handle):
        ...
    
    class Effect(Handle, Generic[WT_STRUCTURE]):
        """
        The GDI+ effect.
        """

        _guid_: ClassVar[GUID | None] = None
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = None

        @classmethod
        def create(cls) -> Self:
            """
            Create the GDI+ effect object by the class-defined GUID.
            """
            if cls._guid_ is None:
                raise RuntimeError('GUID is not defined by Effect subclass.')
            if cls._parameters_ is None:
                raise RuntimeError('Parameters Structure is not defined by Effect subclass.')
            effect = LPGPEFFECT()
            status = GdipCreateEffect(cls._guid_, byref(effect))
            if status != Ok:
                raise GdipError(status)
            return cls(effect.value)

        def close(self):
            status = GdipDeleteEffect(self)
            if status != Ok:
                raise GdipError(status)
            self._closed = True

        @property
        def parameters(self) -> WT_STRUCTURE:
            """
            Get the parameters of this effect.
            """
            params = self._parameters_()
            size = UINT(sizeof(self._parameters_))
            status = GdipGetEffectParameters(self, byref(size), byref(params))
            if status != Ok:
                raise GdipError(status)
            return params

        @parameters.setter
        def parameters(self, params: WT_STRUCTURE):
            status = GdipSetEffectParameters(self, byref(params), sizeof(self._parameters_))
            if status != Ok:
                raise GdipError(status)

        @property
        def parameter_size(self) -> int:
            """
            Get the size of the parameters of this effect.
            """
            size = UINT()
            status = GdipGetEffectParameterSize(self, byref(size))
            if status != Ok:
                raise GdipError(status)
            return size.value

    class BlurEffect(Effect[BlurParams]):
        """
        The GDI+ blur effect.
        """

        _guid_: ClassVar[GUID | None] = BlurEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = BlurParams

        @property
        def radius(self) -> float:
            return self.parameters.radius

        @radius.setter
        def radius(self, radius: float):
            params = self.parameters
            params.radius = radius
            self.parameters = params

        @property
        def expand_edge(self) -> bool:
            return bool(self.parameters.expandEdge)

        @expand_edge.setter
        def expand_edge(self, expand_edge: bool):
            params = self.parameters
            params.expandEdge = BOOL(expand_edge)
            self.parameters = params

    class SharpenEffect(Effect[SharpenParams]):
        """
        The GDI+ sharpen effect.
        """

        _guid_: ClassVar[GUID | None] = SharpenEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = SharpenParams

        @property
        def radius(self) -> float:
            return self.parameters.radius

        @radius.setter
        def radius(self, radius: float):
            params = self.parameters
            params.radius = radius
            self.parameters = params

        @property
        def amount(self) -> float:
            return self.parameters.amount

        @amount.setter
        def amount(self, amount: float):
            params = self.parameters
            params.amount = amount
            self.parameters = params

    class ColorMatrixEffect(Effect[ColorMatrix]):
        """
        The GDI+ color matrix effect.
        """

        _guid_: ClassVar[GUID | None] = ColorMatrixEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = ColorMatrix

        @property
        def matrix(self) -> list[tuple[float, float, float, float, float]]:
            return [tuple(a) for a in self.parameters]

        @matrix.setter
        def matrix(self, matrix: ColorMatrix | Iterable[float] | Iterable[Iterable[float]]):
            if not isinstance(matrix, ColorMatrix):
                l = []
                def recursive(u):
                    try:
                        for x in u:
                            recursive(x)
                    except:
                        l.append(u)
                recursive(matrix)
                if len(l) != 5 * 5:
                    raise ValueError('Invalid color matrix')
                matrix_mem = (FLOAT * (5 * 5))(*l)
                matrix = i_cast(matrix_mem, PTR(ColorMatrix)).contents
            self.parameters = matrix

    class ColorLUTEffect(Effect[ColorLUTParams]):
        """
        The GDI+ color look-up table effect.
        """

        _guid_: ClassVar[GUID | None] = ColorLUTEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = ColorLUTParams

        @property
        def lut_b(self) -> list[int]:
            params = self.parameters
            return [params.lutB.lut[i] for i in range(256)]

        @lut_b.setter
        def lut_b(self, values: Sequence[int]):
            if len(values) != 256:
                raise ValueError('Invalid argument: expected exactly 256 values.')
            params = self.parameters
            for i in range(256):
                params.lutB.lut[i] = values[i]
            self.parameters = params

        @property
        def lut_g(self) -> list[int]:
            params = self.parameters
            return [params.lutG.lut[i] for i in range(256)]

        @lut_g.setter
        def lut_g(self, values: Sequence[int]):
            if len(values) != 256:
                raise ValueError('Invalid argument: expected exactly 256 values.')
            params = self.parameters
            for i in range(256):
                params.lutG.lut[i] = values[i]
            self.parameters = params

        @property
        def lut_r(self) -> list[int]:
            params = self.parameters
            return [params.lutR.lut[i] for i in range(256)]

        @lut_r.setter
        def lut_r(self, values: Sequence[int]):
            if len(values) != 256:
                raise ValueError('Invalid argument: expected exactly 256 values.')
            params = self.parameters
            for i in range(256):
                params.lutR.lut[i] = values[i]
            self.parameters = params

        @property
        def lut_a(self) -> list[int]:
            params = self.parameters
            return [params.lutA.lut[i] for i in range(256)]

        @lut_a.setter
        def lut_a(self, values: Sequence[int]):
            if len(values) != 256:
                raise ValueError('Invalid argument: expected exactly 256 values.')
            params = self.parameters
            for i in range(256):
                params.lutA.lut[i] = values[i]
            self.parameters = params

    class BrightnessContrastEffect(Effect[BrightnessContrastParams]):
        """
        The GDI+ brightness/contrast effect.
        """

        _guid_: ClassVar[GUID | None] = BrightnessContrastEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = BrightnessContrastParams

        @property
        def brightness_level(self) -> int:
            return self.parameters.brightnessLevel

        @brightness_level.setter
        def brightness_level(self, brightness_level: int):
            params = self.parameters
            params.brightnessLevel = brightness_level
            self.parameters = params

        @property
        def contrast_level(self) -> int:
            return self.parameters.contrastLevel

        @contrast_level.setter
        def contrast_level(self, contrast_level: int):
            params = self.parameters
            params.contrastLevel = contrast_level
            self.parameters = params

    class HueSaturationLightnessEffect(Effect[HueSaturationLightnessParams]):
        """
        The GDI+ hue/saturation/lightness effect.
        """

        _guid_: ClassVar[GUID | None] = HueSaturationLightnessEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = HueSaturationLightnessParams

        @property
        def hue_level(self) -> int:
            return self.parameters.hueLevel

        @hue_level.setter
        def hue_level(self, hue_level: int):
            params = self.parameters
            params.hueLevel = hue_level
            self.parameters = params

        @property
        def saturation_level(self) -> int:
            return self.parameters.saturationLevel

        @saturation_level.setter
        def saturation_level(self, saturation_level: int):
            params = self.parameters
            params.saturationLevel = saturation_level
            self.parameters = params

        @property
        def lightness_level(self) -> int:
            return self.parameters.lightnessLevel

        @lightness_level.setter
        def lightness_level(self, lightness_level: int):
            params = self.parameters
            params.lightnessLevel = lightness_level
            self.parameters = params

    class LevelsEffect(Effect[LevelsParams]):
        """
        The GDI+ levels effect.
        """

        _guid_: ClassVar[GUID | None] = LevelsEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = LevelsParams

        @property
        def highlight(self) -> int:
            return self.parameters.highlight

        @highlight.setter
        def highlight(self, highlight: int):
            params = self.parameters
            params.highlight = highlight
            self.parameters = params

        @property
        def midtone(self) -> int:
            return self.parameters.midtone

        @midtone.setter
        def midtone(self, midtone: int):
            params = self.parameters
            params.midtone = midtone
            self.parameters = params

        @property
        def shadow(self) -> int:
            return self.parameters.shadow

        @shadow.setter
        def shadow(self, shadow: int):
            params = self.parameters
            params.shadow = shadow
            self.parameters = params

    class TintEffect(Effect[TintParams]):
        """
        The GDI+ tint effect.
        """

        _guid_: ClassVar[GUID | None] = TintEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = TintParams

        @property
        def hue(self) -> int:
            return self.parameters.hue

        @hue.setter
        def hue(self, hue: int):
            params = self.parameters
            params.hue = hue
            self.parameters = params

        @property
        def amount(self) -> int:
            return self.parameters.amount

        @amount.setter
        def amount(self, amount: int):
            params = self.parameters
            params.amount = amount
            self.parameters = params

    class ColorBalanceEffect(Effect[ColorBalanceParams]):
        """
        The GDI+ color balance effect.
        """

        _guid_: ClassVar[GUID | None] = ColorBalanceEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = ColorBalanceParams

        @property
        def cyan_red(self) -> int:
            return self.parameters.cyanRed

        @cyan_red.setter
        def cyan_red(self, cyan_red: int):
            params = self.parameters
            params.cyanRed = cyan_red
            self.parameters = params

        @property
        def magenta_green(self) -> int:
            return self.parameters.magentaGreen

        @magenta_green.setter
        def magenta_green(self, magenta_green: int):
            params = self.parameters
            params.magentaGreen = magenta_green
            self.parameters = params

        @property
        def yellow_blue(self) -> int:
            return self.parameters.yellowBlue

        @yellow_blue.setter
        def yellow_blue(self, yellow_blue: int):
            params = self.parameters
            params.yellowBlue = yellow_blue
            self.parameters = params

    class RedEyeCorrectionEffect(Effect[RedEyeCorrectionParams]):
        """
        The GDI+ red-eye correction effect.
        """

        _guid_: ClassVar[GUID | None] = RedEyeCorrectionEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = RedEyeCorrectionParams
        _internal_array_holdref: IArray[RECT]

        @property
        def areas(self) -> list[RECT]:
            params = self.parameters
            count = params.numberOfAreas
            return [params.areas[i] for i in range(count)]

        @areas.setter
        def areas(self, areas: Sequence[RECT | RectF]):
            if not areas:
                params = self.parameters
                params.numberOfAreas = 0
                params.areas = i_cast(NULL, POINTER(RECT))
                self.parameters = params
                return
            array = (RECT * len(areas))()
            for i, rect in enumerate(areas):
                if isinstance(rect, RECT):
                    array[i] = rect
                else:
                    array[i] = Gdiplus.RectF_to_Rect(rect)
            self._internal_array_holdref = array
            params = self.parameters
            params.numberOfAreas = len(areas)
            params.areas = i_cast(array, POINTER(RECT))
            self.parameters = params

        @property
        def number_of_areas(self) -> int:
            return self.parameters.numberOfAreas

    class ColorCurveEffect(Effect[ColorCurveParams]):
        """
        The GDI+ color curve effect.
        """

        _guid_: ClassVar[GUID | None] = ColorCurveEffectGuid
        _parameters_: ClassVar[type[WT_STRUCTURE] | None] = ColorCurveParams

        @property
        def adjustment(self) -> int:
            return self.parameters.adjustment

        @adjustment.setter
        def adjustment(self, adjustment: int):
            params = self.parameters
            params.adjustment = adjustment
            self.parameters = params

        @property
        def channel(self) -> int:
            return self.parameters.channel

        @channel.setter
        def channel(self, channel: int):
            params = self.parameters
            params.channel = channel
            self.parameters = params

        @property
        def adjust_value(self) -> int:
            return self.parameters.adjustValue

        @adjust_value.setter
        def adjust_value(self, adjust_value: int):
            params = self.parameters
            params.adjustValue = adjust_value
            self.parameters = params