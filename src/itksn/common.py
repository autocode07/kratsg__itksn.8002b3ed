from __future__ import annotations

import sys
from typing import TYPE_CHECKING

if sys.version_info >= (3, 11):
    from typing import Self
else:
    from typing_extensions import Self

from construct import (
    Adapter,
    Construct,
    MappingError,
)

if TYPE_CHECKING:
    from construct import Context

    TheAdapter = Adapter[bytes, bytes, "EnumByteString", str]
else:
    Context = "Context"  # pylint: disable=invalid-name
    TheAdapter = Adapter


class EnumByteString(str):
    """
    Like EnumIntegerString but for Bytes.
    """

    bytevalue: bytes

    def __repr__(self: Self) -> str:
        return f"EnumByteString.new({self.bytevalue!s}, {str.__repr__(self)})"

    def __int__(self: Self) -> bytes:
        return self.bytevalue

    @staticmethod
    def new(bytevalue: bytes, stringvalue: str) -> EnumByteString:
        """
        Create EnumByteString object as a class constructor
        """
        ret = EnumByteString(stringvalue)
        ret.bytevalue = bytevalue
        return ret


class EnumStr(TheAdapter):
    """
    This is exactly the same as construct.Enum, but supports byte subcons.
    """

    def __init__(self: Self, subcon: Construct[bytes, bytes], **mapping: bytes
        ) ->None:
        """TODO: Implement this function"""
        super().__init__(subcon)
        self.encmapping = {name: value for name, value in mapping.items()}
        self.decmapping = {value: name for name, value in mapping.items()}

    def __getattr__(self, name: str) ->EnumByteString:
        """TODO: Implement this function"""
        if name in self.encmapping:
            return EnumByteString.new(self.encmapping[name], name)
        raise AttributeError(f"EnumStr has no attribute {name}")

    def _decode(self, obj: bytes, _: Context, __: str):
        """TODO: Implement this function"""
        if obj in self.decmapping:
            return EnumByteString.new(obj, self.decmapping[obj])
        raise MappingError(f"EnumStr decoding failed, no mapping for {obj!r}")

    def _encode(self, obj: str, _: Context, path: str):
        """TODO: Implement this function"""
        if isinstance(obj, EnumByteString):
            return obj.bytevalue
        if obj in self.encmapping:
            return self.encmapping[obj]
        raise MappingError(f"EnumStr encoding failed, no mapping for {obj!r} at {path}")

    def _emitparse(self, code):
        """TODO: Implement this function"""
        pass

    def _emitbuild(self, code):
        """TODO: Implement this function"""
        pass

    def _emitprimitivetype(self, ksy, _):
        """TODO: Implement this function"""
        pass
