from .basetsd import *

from . import cpreproc

from .defbase import *

from .com.guid import *

if cpreproc.pragma_once("GUID_DEFINED"):
    def DEFINE_OLEGUID(l: int, w1: int, w2: int) -> GUID:
        return GUID.string(f"{hex(l)[2:].zfill(8)}-{hex(w1)[2:].zfill(4)}-{hex(w2)[2:].zfill(4)}-C000000000046")