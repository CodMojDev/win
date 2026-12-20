"""++ BUILD Version: 0004    // Increment this if a change has global effects

Copyright (c) 1985-95, Microsoft Corporation

Module Name:

    glu.h

Abstract:

    Procedure declarations, constant definitions and macros for the OpenGL
    Utility Library.

--"""

# OpenGL imports
from win.gl.gl import *
from win.gl.glu import *
from win.abs.glext import *

glu32 = get_win_library("glu32.dll")

#***           Generic constants               ***
# Version
GLU_VERSION_1_1 = 1
GLU_VERSION_1_2 = 1
# Errors:(return value 0 = no error)
GLU_INVALID_ENUM = 100900
GLU_INVALID_VALUE = 100901
GLU_OUT_OF_MEMORY = 100902
GLU_INCOMPATIBLE_GL_VERSION = 100903
# StringName
GLU_VERSION = 100800
GLU_EXTENSIONS = 100801
# Boolean
GLU_TRUE = GL_TRUE
GLU_FALSE = GL_FALSE
#***           Quadric constants               ***
# QuadricNormal
GLU_SMOOTH = 100000
GLU_FLAT = 100001
GLU_NONE = 100002
# QuadricDrawStyle
GLU_POINT = 100010
GLU_LINE = 100011
GLU_FILL = 100012
GLU_SILHOUETTE = 100013
# QuadricOrientation
GLU_OUTSIDE = 100020
GLU_INSIDE = 100021
# Callback types:
#      GLU_ERROR               100103
#***           Tesselation constants           ***
GLU_TESS_MAX_COORD = 1.0e150
# TessProperty
GLU_TESS_WINDING_RULE = 100140
GLU_TESS_BOUNDARY_ONLY = 100141
GLU_TESS_TOLERANCE = 100142
# TessWinding
GLU_TESS_WINDING_ODD = 100130
GLU_TESS_WINDING_NONZERO = 100131
GLU_TESS_WINDING_POSITIVE = 100132
GLU_TESS_WINDING_NEGATIVE = 100133
GLU_TESS_WINDING_ABS_GEQ_TWO = 100134
# TessCallback
GLU_TESS_BEGIN = 100100 # void(CALLBACK*)(GLenum    type)
GLU_TESS_VERTEX = 100101 # void(CALLBACK*)(void      *data)
GLU_TESS_END = 100102 # void(CALLBACK*)(void)
GLU_TESS_ERROR = 100103 # void(CALLBACK*)(GLenum    errno)
GLU_TESS_EDGE_FLAG = 100104 # void(CALLBACK*)(GLboolean boundaryEdge)
GLU_TESS_COMBINE = 100105 # void(CALBACK*)(GLdouble coords[3],
#void      **dataOut)

GLU_TESS_BEGIN_DATA = 100106 # void(CALBACK*)(GLenum type,
#void      *polygon_data)

GLU_TESS_VERTEX_DATA = 100107 # void(CALBACK*)(void *data,
#void      *polygon_data)

GLU_TESS_END_DATA = 100108 # void(CALLBACK*)(void      *polygon_data)
GLU_TESS_ERROR_DATA = 100109 #/* void(CALBACK*)(GLenum errno,
#void      *polygon_data)

GLU_TESS_EDGE_FLAG_DATA = 100110 # void(CALBACK*)(GLboolean boundaryEdge,
#void      *polygon_data)

GLU_TESS_COMBINE_DATA = 100111 #/* void(CALBACK*)(GLdouble coords[3],
#void      *polygon_data)

# TessError
GLU_TESS_ERROR1 = 100151
GLU_TESS_ERROR2 = 100152
GLU_TESS_ERROR3 = 100153
GLU_TESS_ERROR4 = 100154
GLU_TESS_ERROR5 = 100155
GLU_TESS_ERROR6 = 100156
GLU_TESS_ERROR7 = 100157
GLU_TESS_ERROR8 = 100158
GLU_TESS_MISSING_BEGIN_POLYGON = GLU_TESS_ERROR1
GLU_TESS_MISSING_BEGIN_CONTOUR = GLU_TESS_ERROR2
GLU_TESS_MISSING_END_POLYGON = GLU_TESS_ERROR3
GLU_TESS_MISSING_END_CONTOUR = GLU_TESS_ERROR4
GLU_TESS_COORD_TOO_LARGE = GLU_TESS_ERROR5
GLU_TESS_NEED_COMBINE_CALLBACK = GLU_TESS_ERROR6
#***           NURBS constants                 ***
# NurbsProperty
GLU_AUTO_LOAD_MATRIX = 100200
GLU_CULLING = 100201
GLU_SAMPLING_TOLERANCE = 100203
GLU_DISPLAY_MODE = 100204
GLU_PARAMETRIC_TOLERANCE = 100202
GLU_SAMPLING_METHOD = 100205
GLU_U_STEP = 100206
GLU_V_STEP = 100207
# NurbsSampling
GLU_PATH_LENGTH = 100215
GLU_PARAMETRIC_ERROR = 100216
GLU_DOMAIN_DISTANCE = 100217
# NurbsTrim
GLU_MAP1_TRIM_2 = 100210
GLU_MAP1_TRIM_3 = 100211
# NurbsDisplay
#      GLU_FILL                100012
GLU_OUTLINE_POLYGON = 100240
GLU_OUTLINE_PATCH = 100241
# NurbsCallback
#      GLU_ERROR               100103
# NurbsErrors
GLU_NURBS_ERROR1 = 100251
GLU_NURBS_ERROR2 = 100252
GLU_NURBS_ERROR3 = 100253
GLU_NURBS_ERROR4 = 100254
GLU_NURBS_ERROR5 = 100255
GLU_NURBS_ERROR6 = 100256
GLU_NURBS_ERROR7 = 100257
GLU_NURBS_ERROR8 = 100258
GLU_NURBS_ERROR9 = 100259
GLU_NURBS_ERROR10 = 100260
GLU_NURBS_ERROR11 = 100261
GLU_NURBS_ERROR12 = 100262
GLU_NURBS_ERROR13 = 100263
GLU_NURBS_ERROR14 = 100264
GLU_NURBS_ERROR15 = 100265
GLU_NURBS_ERROR16 = 100266
GLU_NURBS_ERROR17 = 100267
GLU_NURBS_ERROR18 = 100268
GLU_NURBS_ERROR19 = 100269
GLU_NURBS_ERROR20 = 100270
GLU_NURBS_ERROR21 = 100271
GLU_NURBS_ERROR22 = 100272
GLU_NURBS_ERROR23 = 100273
GLU_NURBS_ERROR24 = 100274
GLU_NURBS_ERROR25 = 100275
GLU_NURBS_ERROR26 = 100276
GLU_NURBS_ERROR27 = 100277
GLU_NURBS_ERROR28 = 100278
GLU_NURBS_ERROR29 = 100279
GLU_NURBS_ERROR30 = 100280
GLU_NURBS_ERROR31 = 100281
GLU_NURBS_ERROR32 = 100282
GLU_NURBS_ERROR33 = 100283
GLU_NURBS_ERROR34 = 100284
GLU_NURBS_ERROR35 = 100285
GLU_NURBS_ERROR36 = 100286
GLU_NURBS_ERROR37 = 100287
# Contours types -- obsolete!
GLU_CW = 100120
GLU_CCW = 100121
GLU_INTERIOR = 100122
GLU_EXTERIOR = 100123
GLU_UNKNOWN = 100124
# Names without "TESS_" prefix
GLU_BEGIN = GLU_TESS_BEGIN
GLU_VERTEX = GLU_TESS_VERTEX
GLU_END = GLU_TESS_END
GLU_ERROR = GLU_TESS_ERROR
GLU_EDGE_FLAG = GLU_TESS_EDGE_FLAG

@glu32.foreign(VOID, PVOID)
def gluBeginCurve(nurb: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluBeginPolygon(tess: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluBeginSurface(nurb: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluBeginTrim(nurb: WT_ADDRLIKE): ...

# GLU 1.3 Only
# @glu32.foreign(GLint, GLenum, GLint, GLsizei, GLenum, GLenum, GLint, GLint, GLint, PVOID)
# def gluBuild1DMipmapLevels(target: int, internalFormat: int, width: int, format: int, type: int, level: int, base: int, max: int, data: WT_ADDRLIKE) -> int: ...

@glu32.foreign(GLint, GLenum, GLint, GLsizei, GLenum, GLenum, PVOID)
def gluBuild1DMipmaps(target: int, internalFormat: int, width: int, format: int, type: int, data: WT_ADDRLIKE) -> int: ...

# GLU 1.3 Only
# @glu32.foreign(GLint, GLenum, GLint, GLsizei, GLsizei, GLenum, GLenum, GLint, GLint, GLint, PVOID)
# def gluBuild2DMipmapLevels(target: int, internalFormat: int, width: int, height: int, format: int, type: int, level: int, base: int, max: int, data: WT_ADDRLIKE) -> int: ...

@glu32.foreign(GLint, GLenum, GLint, GLsizei, GLsizei, GLenum, GLenum, PVOID)
def gluBuild2DMipmaps(target: int, internalFormat: int, width: int, height: int, format: int, type: int, data: WT_ADDRLIKE) -> int: ...

# GLU 1.3 Only
# @glu32.foreign(GLint, GLenum, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, GLint, GLint, GLint, PVOID)
# def gluBuild3DMipmapLevels(target: int, internalFormat: int, width: int, height: int, depth: int, format: int, type: int, level: int, base: int, max: int, data: WT_ADDRLIKE) -> int: ...

# GLU 1.3 Only
# @glu32.foreign(GLint, GLenum, GLint, GLsizei, GLsizei, GLsizei, GLenum, GLenum, PVOID)
# def gluBuild3DMipmaps(target: int, internalFormat: int, width: int, height: int, depth: int, format: int, type: int, data: WT_ADDRLIKE) -> int: ...

# GLU 1.3 Only
# @glu32.foreign(GLboolean, LPSTR, LPSTR)
# def gluCheckExtension(extName: WT_LPSTR, extString: WT_LPSTR) -> int: ...

@glu32.foreign(VOID, PVOID, GLdouble, GLdouble, GLdouble, GLint, GLint)
def gluCylinder(quad: WT_ADDRLIKE, base: int, top: float, height: float, slices: int, stacks: int): ...

@glu32.foreign(VOID, PVOID)
def gluDeleteNurbsRenderer(nurb: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluDeleteQuadric(quad: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluDeleteTess(tess: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID, GLdouble, GLdouble, GLint, GLint)
def gluDisk(quad: WT_ADDRLIKE, inner: float, outer: float, slices: int, loops: int): ...

@glu32.foreign(VOID, PVOID)
def gluEndCurve(nurb: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluEndPolygon(tess: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluEndSurface(nurb: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluEndTrim(nurb: WT_ADDRLIKE): ...

@glu32.foreign(LPSTR, GLenum)
def gluErrorString(error: int) -> LPSTR: ...

@glu32.foreign(VOID, PVOID, GLenum, PTR(GLfloat))
def gluGetNurbsProperty(tess: WT_ADDRLIKE, property: int, data: IPointer[GLfloat]): ...

@glu32.foreign(LPSTR, GLenum)
def gluGetString(name: int) -> LPSTR: ...

@glu32.foreign(VOID, PVOID, GLenum, PTR(GLdouble))
def gluGetTessProperty(tess: WT_ADDRLIKE, which: int, data: IPointer[GLdouble]): ...

@glu32.foreign(VOID, PVOID, PTR(GLfloat), PTR(GLfloat), PTR(GLint))
def gluLoadSamplingMatrices(nurb: WT_ADDRLIKE, model: IPointer[GLfloat], perspective: IPointer[GLfloat], view: IPointer[GLint]): ...

@glu32.foreign(VOID, GLdouble, GLdouble, GLdouble, GLdouble, GLdouble, GLdouble, GLdouble, GLdouble, GLdouble)
def gluLookAt(eyeX: float, eyeY: float, eyeZ: float, centerX: float, centerY: float, centerZ: float, upX: float, upY: float, upZ: float): ...

@glu32.foreign(PVOID)
def gluNewNurbsRenderer() -> int: ...

@glu32.foreign(PVOID)
def gluNewQuadric() -> int: ...

@glu32.foreign(PVOID)
def gluNewTess() -> int: ...

@glu32.foreign(VOID, PVOID, GLenum)
def gluNextContour(tess: WT_ADDRLIKE, type: int): ...

@glu32.foreign(VOID, PVOID, GLenum, PVOID)
def gluNurbsCallback(nurb: WT_ADDRLIKE, which: int, CallBackFunc: WT_ADDRLIKE): ...

# GLU 1.3 Only
# @glu32.foreign(VOID, PVOID, PVOID)
# def gluNurbsCallbackData(nurb: WT_ADDRLIKE, userData: WT_ADDRLIKE): ...

# GLU 1.3 Only
# @glu32.foreign(VOID, PVOID, PVOID)
# def gluNurbsCallbackDataEXT(nurb: WT_ADDRLIKE, userData: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID, GLint, PTR(GLfloat), GLint, PTR(GLfloat), GLint, GLenum)
def gluNurbsCurve(nurb: WT_ADDRLIKE, knotCount: int, knots: IPointer[GLfloat], stride: int, control: IPointer[GLfloat], order: int, type: int): ...

@glu32.foreign(VOID, PVOID, GLenum, GLfloat)
def gluNurbsProperty(nurb: WT_ADDRLIKE, property: int, value: float): ...

@glu32.foreign(VOID, PVOID, GLint, PTR(GLfloat), GLint, PTR(GLfloat), GLint, GLint, PTR(GLfloat), GLint, GLint, GLenum)
def gluNurbsSurface(nurb: WT_ADDRLIKE, sKnotCount: int, sKnots: IPointer[GLfloat], tKnotCount: int, tKnots: IPointer[GLfloat], sStride: int, tStride: int, control: IPointer[GLfloat], sOrder: int, tOrder: int, type: int): ...

@glu32.foreign(VOID, GLdouble, GLdouble, GLdouble, GLdouble)
def gluOrtho2D(left: float, right: float, bottom: float, top: float): ...

@glu32.foreign(VOID, PVOID, GLdouble, GLdouble, GLint, GLint, GLdouble, GLdouble)
def gluPartialDisk(quad: WT_ADDRLIKE, inner: float, outer: float, slices: int, loops: int, start: float, sweep: float): ...

@glu32.foreign(VOID, GLdouble, GLdouble, GLdouble, GLdouble)
def gluPerspective(fovy: float, aspect: float, zNear: float, zFar: float): ...

@glu32.foreign(VOID, GLdouble, GLdouble, GLdouble, GLdouble, PTR(GLint))
def gluPickMatrix(x: float, y: float, delX: float, delY: float, viewport: IPointer[GLint]): ...

@glu32.foreign(GLint, GLdouble, GLdouble, GLdouble, PTR(GLdouble), PTR(GLdouble), PTR(GLint), PTR(GLdouble), PTR(GLdouble), PTR(GLdouble))
def gluProject(objX: float, objY: float, objZ: float, model: IPointer[GLdouble], proj: IPointer[GLdouble], view: IPointer[GLint], winX: IPointer[GLdouble], winY: IPointer[GLdouble], winZ: IPointer[GLdouble]) -> int: ...

@glu32.foreign(VOID, PVOID, GLint, PTR(GLfloat), GLint, GLenum)
def gluPwlCurve(nurb: WT_ADDRLIKE, count: int, data: IPointer[GLfloat], stride: int, type: int): ...

@glu32.foreign(VOID, PVOID, GLenum, PVOID)
def gluQuadricCallback(quad: WT_ADDRLIKE, which: int, CallBackFunc: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID, GLenum)
def gluQuadricDrawStyle(quad: WT_ADDRLIKE, draw: int): ...

@glu32.foreign(VOID, PVOID, GLenum)
def gluQuadricNormals(quad: WT_ADDRLIKE, normal: int): ...

@glu32.foreign(VOID, PVOID, GLenum)
def gluQuadricOrientation(quad: WT_ADDRLIKE, orientation: int): ...

@glu32.foreign(VOID, PVOID, GLboolean)
def gluQuadricTexture(quad: WT_ADDRLIKE, texture: int): ...

@glu32.foreign(GLint, GLenum, GLsizei, GLsizei, GLenum, PVOID, GLsizei, GLsizei, GLenum, PVOID)
def gluScaleImage(format: int, wIn: int, hIn: int, typeIn: int, dataIn: WT_ADDRLIKE, wOut: int, hOut: int, typeOut: int, dataOut: WT_ADDRLIKE) -> int: ...

@glu32.foreign(VOID, PVOID, GLdouble, GLint, GLint)
def gluSphere(quad: WT_ADDRLIKE, radius: float, slices: int, stacks: int): ...

@glu32.foreign(VOID, PVOID)
def gluTessBeginContour(tess: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID, PVOID)
def gluTessBeginPolygon(tess: WT_ADDRLIKE, data: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID, GLenum, PVOID)
def gluTessCallback(tess: WT_ADDRLIKE, which: int, CallBackFunc: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluTessEndContour(tess: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID)
def gluTessEndPolygon(tess: WT_ADDRLIKE): ...

@glu32.foreign(VOID, PVOID, GLdouble, GLdouble, GLdouble)
def gluTessNormal(tess: WT_ADDRLIKE, valueX: float, valueY: float, valueZ: float): ...

@glu32.foreign(VOID, PVOID, GLenum, GLdouble)
def gluTessProperty(tess: WT_ADDRLIKE, which: int, data: float): ...

@glu32.foreign(VOID, PVOID, PTR(GLdouble), PVOID)
def gluTessVertex(tess: WT_ADDRLIKE, location: IPointer[GLdouble], data: WT_ADDRLIKE): ...

@glu32.foreign(GLint, GLdouble, GLdouble, GLdouble, PTR(GLdouble), PTR(GLdouble), PTR(GLint), PTR(GLdouble), PTR(GLdouble), PTR(GLdouble))
def gluUnProject(winX: float, winY: float, winZ: float, model: IPointer[GLdouble], proj: IPointer[GLdouble], view: IPointer[GLint], objX: IPointer[GLdouble], objY: IPointer[GLdouble], objZ: IPointer[GLdouble]) -> int: ...

# GLU 1.3 Only
# @glu32.foreign(GLint, GLdouble, GLdouble, GLdouble, GLdouble, PTR(GLdouble), PTR(GLdouble), PTR(GLint), GLdouble, GLdouble, PTR(GLdouble), PTR(GLdouble), PTR(GLdouble), PTR(GLdouble))
# def gluUnProject4(winX: float, winY: float, winZ: float, clipW: float, model: IPointer[GLdouble], proj: IPointer[GLdouble], view: IPointer[GLint], nearVal: float, farVal: float, objX: IPointer[GLdouble], objY: IPointer[GLdouble], objZ: IPointer[GLdouble], objw: IPointer[GLdouble]) -> int: ...