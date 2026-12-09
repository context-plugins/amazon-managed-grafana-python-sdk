from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user import User, UserDict


class PermissionEntry(SdkBaseModel):
    user: User
    role: str
    """Specifies whether the user or group has the Admin, Editor, or Viewer role."""


class PermissionEntryDict(TypedDict):
    user: UserDict
    role: str
