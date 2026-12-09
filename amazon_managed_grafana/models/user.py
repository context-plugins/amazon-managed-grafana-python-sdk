from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class User(SdkBaseModel):
    id: str
    """The ID of the user or group. Pattern:
    ^([0-9a-fA-F]{10}-|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$"""

    type_: str = Field(alias="type")
    """Specifies whether this is a single user or a group."""


class UserDict(TypedDict):
    id: str
    type_: str
